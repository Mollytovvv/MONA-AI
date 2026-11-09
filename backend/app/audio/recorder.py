import threading

import numpy as np
import sounddevice as sd


SAMPLE_RATE = 16000
CHANNELS = 1
MAX_DURATION = 60
MAX_FRAMES = SAMPLE_RATE * MAX_DURATION


class MicrophoneRecorder:
    def __init__(self):
        self._stream = None
        self._chunks = []
        self._frames = 0
        self._recording = False
        self._lock = threading.Lock()

    def _audio_callback(self, indata, frames, time_info, status):
        with self._lock:
            self._chunks.append(indata.copy())
            self._frames += frames

            if self._frames >= MAX_FRAMES:
                self._recording = False
                raise sd.CallbackStop

    def start(self):
        if self._stream is not None:
            raise RuntimeError("A recording session already exists.")

        self._chunks = []
        self._frames = 0
        self._recording = True

        try:
            self._stream = sd.InputStream(
                samplerate=SAMPLE_RATE,
                channels=CHANNELS,
                dtype="float32",
                callback=self._audio_callback
            )

            self._stream.start()

        except Exception:
            self._stream = None
            self._recording = False
            raise

        return {
            "status": "recording",
            "sample_rate": SAMPLE_RATE,
            "maximum_duration_seconds": MAX_DURATION
        }

    def stop(self):
        if self._stream is None:
            raise RuntimeError("There is no active recording session.")

        stream = self._stream

        try:
            if stream.active:
                stream.stop()
        finally:
            stream.close()
            self._stream = None
            self._recording = False

        with self._lock:
            if not self._chunks:
                raise RuntimeError("No audio was captured.")

            audio = np.concatenate(
                self._chunks,
                axis=0
            ).flatten()

            self._chunks = []

        return audio

    def get_status(self):
        return {
            "recording": self._recording,
            "maximum_duration_seconds": MAX_DURATION
        }


recorder = MicrophoneRecorder()
