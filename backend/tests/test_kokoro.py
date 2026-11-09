import sounddevice as sd
import soundfile as sf
from pathlib import Path
from kokoro_onnx import Kokoro

MODEL_DIR = Path(__file__).resolve().parents[1] / "models" / "kokoro"

MODEL_PATH = MODEL_DIR / "kokoro-v1.0.int8.onnx"
VOICE_PATH = MODEL_DIR / "voices-v1.0.bin"

VOICE = "af_heart"

def main():
    print("Loading MONA's Kokoro voice engine...")

    kokoro = Kokoro(
        str(MODEL_PATH),
        str(VOICE_PATH)
    )

    message = (
        "Hello! I am MONA, your personal artificial intelligence "
        "assistant. It is a pleasure to finally speak with you. "
        "How can I help you today?"
    )

    print(f"Generating speech using {VOICE}...")

    samples, sample_rate = kokoro.create(
        message,
        voice=VOICE,
        speed=1.0,
        lang="en-us"
    )

    output_path = MODEL_DIR / "mona_voice_test.wav"

    sf.write(output_path, samples, sample_rate)

    print(f"Audio saved to: {output_path}")
    print("MONA is speaking...")

    sd.play(samples, sample_rate)
    sd.wait()

    print("Speech test completed.")

if __name__ == "__main__":
    main()
