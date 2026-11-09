import sounddevice as sd
import numpy as np


SAMPLE_RATE = 16000
CHANNELS = 1


def get_microphone_devices():
    devices = sd.query_devices()

    microphones = []

    for index, device in enumerate(devices):
        if device["max_input_channels"] > 0:
            microphones.append({
                "id": index,
                "name": device["name"],
                "channels": device["max_input_channels"],
                "sample_rate": device["default_samplerate"]
            })

    return microphones


def record_audio(duration: float = 5.0):
    if duration <= 0 or duration > 60:
        raise ValueError("Recording duration must be between 0 and 60 seconds.")

    recording = sd.rec(
        int(duration * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype="float32"
    )

    sd.wait()

    audio = np.asarray(recording, dtype=np.float32).flatten()

    return audio
