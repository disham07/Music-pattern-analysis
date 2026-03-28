# Music-pattern-analysis
A Python-based audio analysis project using Librosa to extract musical features from a song. It computes tempo, beats, duration, and visualizes waveform, spectrogram, and patterns. Results are exported to CSV, showcasing digital signal processing and music data analysis techniques.
# 🎵 Music Analysis using Python (Librosa)

## 📌 Overview
This project analyzes an audio file (`song.mp3`) and extracts useful musical features such as tempo, beats, waveform, spectrogram, and MFCC patterns using Python.

It also visualizes audio data and saves key results into a CSV file.

---

## 🚀 Features

- ✅ Load and process audio file
- ✅ Calculate sample rate and duration
- ✅ Detect tempo (BPM) and beats
- ✅ Waveform visualization
- ✅ Spectrogram (frequency vs time) visualization
- ✅ Beat detection and visualization
- ✅ MFCC feature extraction (for pattern recognition)
- ✅ Beat intensity heatmap
- ✅ Export results to CSV file

---

## 🛠️ Technologies Used

- Python
- Librosa (audio analysis)
- NumPy
- Matplotlib
- Pandas
## 📂 Project Structure


│── main.py
│── song.mp3
│── music_analysis.csv (generated output)
## ⚙️ Installation

Install the required libraries:

```bash
pip install librosa numpy matplotlib pandas
---

The program will:

Print:
Sample rate
Audio length
Duration
Tempo (BPM)
Number of beats
Display:
Waveform plot
Spectrogram
Beat visualization
Heatmap

Generate:

music_analysis.csv

