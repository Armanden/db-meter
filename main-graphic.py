import pyaudio
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Audio settings
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

# Initialize PyAudio
p = pyaudio.PyAudio()
stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

# Matplotlib figure
fig, ax = plt.subplots()
bar = ax.bar([0], [0], width=0.5, color='green')
peak_bar = ax.bar([0], [0], width=0.5, color='red', alpha=0.3)  # peak indicator
ax.set_ylim(0, 100)  # dB scale
ax.set_xticks([])  # hide x-axis
ax.set_ylabel("dB")
plt.title("Vertical dB Meter")

# Track peak value
peak_value = [0]

def update(frame):
    data = stream.read(CHUNK, exception_on_overflow=False)
    audio_data = np.frombuffer(data, dtype=np.int16)
    rms = np.sqrt(np.mean(audio_data**2))
    
    if rms > 0:
        db = 20 * np.log10(rms / 32767) + 100  # normalize to 0-100 dB
    else:
        db = 0
    db = max(0, min(db, 100))
    
    # Update bar height
    bar[0].set_height(db)
    
    # Update peak (slow decay)
    if db > peak_value[0]:
        peak_value[0] = db
    else:
        peak_value[0] *= 0.95  # decay factor
    peak_bar[0].set_height(peak_value[0])
    
    # Color coding
    if db < 50:
        bar[0].set_color('green')
    elif db < 80:
        bar[0].set_color('orange')
    else:
        bar[0].set_color('red')
    
    return bar, peak_bar

ani = FuncAnimation(fig, update, interval=50, blit=False)
plt.show()

# Cleanup
stream.stop_stream()
stream.close()
p.terminate()
