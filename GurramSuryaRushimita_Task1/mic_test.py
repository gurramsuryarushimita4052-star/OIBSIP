import pyaudio
import wave

p = pyaudio.PyAudio()

FORMAT = pyaudio.paInt16
CHANNELS = 2
RATE = 44100
CHUNK = 1024
DEVICE_INDEX = 1
RECORD_SECONDS = 5

try:
    stream = p.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=RATE,
        input=True,
        input_device_index=DEVICE_INDEX,
        frames_per_buffer=CHUNK
    )

    print("Microphone connected!")
    print("Speak clearly for 5 seconds...")

    frames = []

    for i in range(int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK, exception_on_overflow=False)
        frames.append(data)

    print("Recording completed!")

    stream.stop_stream()
    stream.close()

    with wave.open("test_voice.wav", "wb") as wf:
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(p.get_sample_size(FORMAT))
        wf.setframerate(RATE)
        wf.writeframes(b"".join(frames))

    print("Saved as test_voice.wav")

except Exception as e:
    print("Error:", e)

finally:
    p.terminate()
