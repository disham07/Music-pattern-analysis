#code to load baahubali

import librosa
audio_file="song.mp3"
y,sr= librosa.load(audio_file)
print("Audio loaded successfully")
print("sample rate=",sr)
print("Audio Length=",len(y))
duration_song= len(y)/sr
print("duration of song in seconds is =",duration_song)

#code to find tempo(beats of the song)

import librosa
import numpy as np
audio_file="song.mp3"
y,sr= librosa.load(audio_file)
tempo,beats=librosa.beat.beat_track(y=y,sr=sr)
print("Tempo=",tempo)
print("Number of beats=", len(beats))

#plotting waveform
import librosa
import librosa.display
import matplotlib.pyplot as plt
audio_file="song.mp3"
y,sr= librosa.load(audio_file)
plt.figure(figsize=(10,4))
librosa.display.waveshow(y,sr=sr)
plt.title("waveform of BAAHUBALI")
plt.xlabel("time")
plt.ylabel("amplitude")
plt.show()


#detect pitch pattern

import librosa
import librosa.display
import matplotlib.pyplot as plt
y, sr = librosa.load("song.mp3")
D = librosa.amplitude_to_db(abs(librosa.stft(y)), ref=np.max)
plt.figure(figsize=(10,4))
librosa.display.specshow(D, sr=sr, x_axis='time', y_axis='hz')
plt.colorbar()
plt.title("Baahubali Spectrogram")
plt.show()

#Beat pattern visualization

import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
y, sr = librosa.load("song.mp3")
tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
beat_times = librosa.frames_to_time(beats, sr=sr)
plt.figure(figsize=(10,4))
librosa.display.waveshow(y, sr=sr, alpha=0.6)
plt.vlines(beat_times, -1, 1, color='red', label="Beats")
plt.title("Beat Detection on Waveform")
plt.xlabel("Time (seconds)")
plt.legend()
plt.show()

#Detect repeated pattern

import librosa
import numpy as np
audio_file = "song.mp3"
y, sr = librosa.load(audio_file)
mfcc = librosa.feature.mfcc(y=y, sr=sr) #mfcc- mel frequency cepstral coefficient for music recognition and pattern detection
print("MFCC Shape:", mfcc.shape)

#beats heatmap

import librosa
import librosa.display
import matplotlib.pyplot as plt
y, sr = librosa.load("song.mp3")
onset_env = librosa.onset.onset_strength(y=y, sr=sr)
plt.figure(figsize=(10,4))
plt.imshow(onset_env.reshape(1,-1), aspect='auto')
plt.title("Beat Intensity Heatmap")
plt.yticks([])
plt.show()

#csv
import pandas as pd
data = {
    "tempo":[tempo],
    "beats":[len(beats)]
}
df = pd.DataFrame(data)
df.to_csv("music_analysis.csv")
print("Results saved to CSV")