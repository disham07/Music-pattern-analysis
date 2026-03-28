#ANIMATION

import librosa
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
import sounddevice as sd

# load audio
y, sr = librosa.load("song.mp3")

# play audio
sd.play(y, sr)

# reduce samples for faster animation
y = y[::100]
x = np.arange(len(y))

fig, ax = plt.subplots()
line, = ax.plot([], [])
ax.set_xlim(0, len(y))
ax.set_ylim(-1, 1)

def update(i):
    line.set_data(x[:i], y[:i])
    return line,

ani = FuncAnimation(fig, update, frames=len(y), interval=20)

plt.show()
