from pathlib import Path
from threading import Lock

import sounddevice as sd
from kokoro_onnx import Kokoro


MODEL_DIR = Path(__file__).resolve().parents[2] / "models" / "kokoro"

MODEL_PATH = MODEL_DIR / "kokoro-v1.0.int8.onnx"
VOICE_PATH = MODEL_DIR / "voices-v1.0.bin"

VOICE = "af_heart"
SPEED = 1.0

_engine = None
_speech_lock = Lock()


def get_engine():
    global _engine

    if _engine is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Kokoro model not found: {MODEL_PATH}")

        if not VOICE_PATH.exists():
            raise FileNotFoundError(f"Kokoro voice file not found: {VOICE_PATH}")

        _engine = Kokoro(
            str(MODEL_PATH),
            str(VOICE_PATH)
        )

    return _engine


def speak(text: str):
    if not isinstance(text, str) or not text.strip():
        return

    with _speech_lock:
        engine = get_engine()

        samples, sample_rate = engine.create(
            text.strip(),
            voice=VOICE,
            speed=SPEED,
            lang="en-us"
        )

        sd.play(samples, sample_rate)
        sd.wait()
