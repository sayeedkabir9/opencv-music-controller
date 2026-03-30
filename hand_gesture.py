import cv2
import threading
import pygame.midi
import time
import math
from cvzone.HandTrackingModule import HandDetector

# =========================
# MIDI INITIALIZATION
# =========================
pygame.midi.init()
player = pygame.midi.Output(0)

instruments = {
    0: "Acoustic Grand Piano",
    27: "Electric Guitar (jazz)",
    29: "Electric Guitar (muted)",
    40: "Violin",
    48: "String Ensemble",
    60: "French Horn",
    75: "Indian Flute",
    80: "Square Lead"
}

instrument_keys = list(instruments.keys())
current_instrument_index = 0
player.set_instrument(instrument_keys[current_instrument_index])

# =========================
# HAND TRACKING
# =========================
cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8)

# =========================
# CHORD MAPPING
# =========================
chords = {
    "left": {
        "thumb": [50, 54, 57],
        "index": [52, 55, 59],
        "middle": [54, 57, 61],
        "ring": [55, 59, 62],
        "pinky": [57, 61, 64]
    },
    "right": {
        "thumb": [62, 66, 69],
        "index": [64, 67, 71],
        "middle": [66, 69, 73],
        "ring": [67, 71, 74],
        "pinky": [69, 73, 76]
    }
}

SUSTAIN_TIME = 2.0
prev_states = {hand: {finger: 0 for finger in chords[hand]} for hand in chords}
latest_action = {hand: {finger: 0 for finger in chords[hand]} for hand in chords}

# =========================
# RECORDING SYSTEM
# =========================
recording = False
recorded_sequence = []
recording_start_time = None

# =========================
# CALIBRATION
# =========================
print("\n✋ Show open hand for calibration...")
time.sleep(2)
calibration_data = []
calibrated_height = 300

for _ in range(30):
    success, img = cap.read()
    if not success:
        continue
    img = cv2.flip(img, 1)
    hands, _ = detector.findHands(img, draw=False)
    if hands:
        hand = hands[0]
        lmList = hand['lmList']
        if len(lmList) >= 13:
            avg_y = sum([pt[1] for pt in lmList[8:13]]) / 5
            calibration_data.append(avg_y)

if calibration_data:
    calibrated_height = sum(calibration_data) / len(calibration_data)

print(f"✅ Calibrated height: {calibrated_height:.2f}\n")

# =========================
# VISUAL WAVE
# =========================
wave_phase = 0

def draw_wave(img, base_y, phase):
    for x in range(0, img.shape[1], 15):
        y = int(base_y + 15 * math.sin((x + phase) * 0.07))
        cv2.circle(img, (x, y), 2, (255, 255, 255), -1)

# =========================
# VIRTUAL KEYBOARD
# =========================
keyboard_notes = [60, 62, 64, 65, 67, 69, 71, 72]
active_notes = set()

def draw_keyboard(img):
    key_width = img.shape[1] // len(keyboard_notes)
    y1 = img.shape[0] - 100
    y2 = img.shape[0] - 20

    for i, note in enumerate(keyboard_notes):
        x1 = i * key_width
        x2 = (i + 1) * key_width

        color = (0, 255, 0) if note in active_notes else (255, 255, 255)
        cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
        cv2.putText(img, str(note), (x1 + 10, y2 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

# =========================
# NOTE STOP THREAD
# =========================
def stop_chord_after_delay(chord_notes, hand_type, finger, action_time):
    if instruments[instrument_keys[current_instrument_index]].startswith("Indian Flute"):
        for _ in range(2):
            for note in chord_notes:
                player.note_off(note, 127)
            time.sleep(0.05)
            for note in chord_notes:
                player.note_on(note, 80)
            time.sleep(0.05)

    time.sleep(SUSTAIN_TIME)

    if latest_action[hand_type][finger] == action_time:
        for note in chord_notes:
            player.note_off(note, 127)
            active_notes.discard(note)

# =========================
# PLAY RECORDING
# =========================
def playback_recording():
    if not recorded_sequence:
        print("⚠️ No recording available")
        return

    print("▶️ Playing recording...")
    start = time.time()

    for event_time, notes, velocity in recorded_sequence:
        wait_time = event_time - (time.time() - start)
        if wait_time > 0:
            time.sleep(wait_time)

        for note in notes:
            player.note_on(note, velocity)
            active_notes.add(note)

        time.sleep(0.5)

        for note in notes:
            player.note_off(note, velocity)
            active_notes.discard(note)

# =========================
# MAIN LOOP
# =========================
cv2.namedWindow("Hand Tracking MIDI Chords", cv2.WINDOW_NORMAL)

while True:
    success, img = cap.read()
    if not success:
        continue

    img = cv2.flip(img, 1)
    hands, img = detector.findHands(img, draw=True, flipType=False)

    cv2.putText(img, "Raise fingers | i: instrument | r: record | p: play | q: quit",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)

    cv2.putText(img, f"Instrument: {instruments[instrument_keys[current_instrument_index]]}",
                (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (100, 255, 255), 2)

    if recording:
        cv2.putText(img, "REC ●", (10, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    if hands:
        for hand in hands:
            hand_type = "right" if hand["type"] == "Left" else "left"
            fingers = detector.fingersUp(hand)
            finger_names = ["thumb", "index", "middle", "ring", "pinky"]

            for i, finger in enumerate(finger_names):
                if finger in chords[hand_type]:
                    current_time = time.time()

                    if fingers[i] == 1 and prev_states[hand_type][finger] == 0:
                        play_chord = chords[hand_type][finger]

                        hand_height = hand["center"][1]
                        height_ratio = max(0.2, min(1.0, calibrated_height / hand_height))
                        velocity = int(height_ratio * 127)

                        for note in play_chord:
                            player.note_on(note, velocity)
                            active_notes.add(note)

                        if recording:
                            recorded_sequence.append((
                                current_time - recording_start_time,
                                play_chord.copy(),
                                velocity
                            ))

                        latest_action[hand_type][finger] = current_time

                    elif fingers[i] == 0 and prev_states[hand_type][finger] == 1:
                        chord_notes = chords[hand_type][finger]
                        threading.Thread(
                            target=stop_chord_after_delay,
                            args=(chord_notes, hand_type, finger, current_time),
                            daemon=True
                        ).start()
                        latest_action[hand_type][finger] = current_time

                    prev_states[hand_type][finger] = fingers[i]

    wave_phase += 10
    draw_wave(img, int(calibrated_height + 80), wave_phase)
    draw_keyboard(img)

    cv2.imshow("Hand Tracking MIDI Chords", img)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

    elif key == ord('i'):
        current_instrument_index = (current_instrument_index + 1) % len(instrument_keys)
        player.set_instrument(instrument_keys[current_instrument_index])
        print(f"🎼 Switched to: {instruments[instrument_keys[current_instrument_index]]}")

    elif key == ord('r'):
        recording = not recording
        if recording:
            recorded_sequence.clear()
            recording_start_time = time.time()
            print("🔴 Recording started")
        else:
            print("⏹️ Recording stopped")

    elif key == ord('p'):
        threading.Thread(target=playback_recording, daemon=True).start()

cap.release()
cv2.destroyAllWindows()
pygame.midi.quit()
