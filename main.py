import pyaudio
import numpy as np

CHUNK = 1024  # Number of audio samples per frame
FORMAT = pyaudio.paInt16  # 16-bit audio
CHANNELS = 1
RATE = 44100  # Sample rate

p = pyaudio.PyAudio()

stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

print("Listening... Press Ctrl+C to stop.")

try:
    while True:
        data = stream.read(CHUNK, exception_on_overflow=False)
        audio_data = np.frombuffer(data, dtype=np.int16)
        rms = np.sqrt(np.mean(audio_data**2))
        db = 20 * np.log10(rms) if rms > 0 else -np.inf
        print(f"Sound Level: {db:.2f} dB")

except KeyboardInterrupt:
    print("Stopping...")

stream.stop_stream()
stream.close()
p.terminate()
