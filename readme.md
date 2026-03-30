# 🎵 Gesture Controlled Virtual MIDI Instrument

A real-time **computer vision based virtual musical instrument** built with **Python, OpenCV, cvzone, MediaPipe, and Pygame MIDI**.

This project uses **hand tracking and finger gestures through webcam input** to play musical chords, switch instruments, record performances, and replay them — all without touching any physical instrument.

---

## 🚀 Features

* ✋ Real-time hand tracking using webcam
* 🎹 Finger gesture-based chord playing
* 🎼 Multiple instrument switching
* 🎙️ Record and playback mode
* 🌊 Animated sound wave visualization
* 🎹 Virtual piano keyboard display
* 🎚️ Dynamic volume control (based on hand height)
* 🎵 Sustain effect for smooth sound
* 🎶 Flute vibrato simulation

---

## 🛠️ Technologies Used

* Python
* OpenCV
* cvzone
* MediaPipe
* Pygame MIDI
* Threading

---

## ⚠️ Python Version Compatibility (Important)

This project depends on **MediaPipe**, which has limited support for newer Python versions.

If you are using **Python 3.13**, you may get:

```
No matching distribution found for mediapipe
```

---

## ✅ Recommended Setup (Python 3.12)

### Step 1: Create virtual environment

```
py -3.12 -m venv .venv312
```

### Step 2: Activate environment

```
.\.venv312\Scripts\activate
```

### Step 3: Install dependencies

```
pip install -r requirements.txt
```

---

## 📦 requirements.txt

Make sure your file contains:

```
opencv-python
cvzone
mediapipe==0.10.14
pygame
```

---

## ▶️ How to Run

```
python gesture_midi.py
```

> ⚠️ Run this project locally (not in Google Colab)
> Requires:
>
> * Webcam access
> * Audio output device
> * MIDI support

---

## 🎮 Controls

| Key | Action                 |
| --- | ---------------------- |
| `i` | Switch instrument      |
| `r` | Start / Stop recording |
| `p` | Playback recording     |
| `q` | Quit                   |

---

## 🎵 Available Instruments

* Acoustic Grand Piano
* Electric Guitar (jazz)
* Electric Guitar (muted)
* Violin
* String Ensemble
* French Horn
* Indian Flute
* Square Lead

---

## ✋ How It Works

### 1. Hand Detection

The webcam captures your hand and tracks finger positions in real time.

---

### 2. Gesture Mapping

Each finger corresponds to a musical chord.

* Thumb → chord
* Index → chord
* Middle → chord
* Ring → chord
* Pinky → chord

Both hands have different chord mappings.

---

### 3. Dynamic Sound Control

Hand height controls volume:

* Lower hand → louder
* Higher hand → softer

---

### 4. Recording System

* Press `r` to start recording
* Press `r` again to stop
* Press `p` to playback

Stores:

* timing
* notes
* velocity

---

### 5. Visual Interface

Includes:

* Hand landmarks
* Animated wave
* Virtual keyboard (active notes highlighted)

---

## 📂 Project Structure

```
gesture-midi/
│
├── gesture_midi.py
├── requirements.txt
└── README.md
```

---

## 💡 Future Improvements

* 🎧 Export recordings as MIDI files
* 🥁 Add drum mode
* 🎼 Add musical scales / ragas
* 🎚️ Pitch bending with hand movement
* 🎹 Improved keyboard UI
* ☁️ Save recordings

---

## 📸 Demo

Add a demo GIF or screenshot here:

```
![Demo](demo.gif)
```

---

## 🌟 Project Idea

This project combines:

* Computer Vision
* Human-Computer Interaction
* Audio Processing
* Real-time Systems

Great for:

* Portfolio projects
* Final year projects
* AI/ML + CV demonstrations

---

## 👨‍💻 Author

**SAYEED**

---
