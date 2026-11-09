from app.audio.microphone import (
    get_microphone_devices,
    record_audio
)

from app.audio.transcription import transcribe_audio


def main():
    print("\n========== MONA AUDIO ENGINE ==========\n")

    print("Available microphones:\n")

    microphones = get_microphone_devices()

    for microphone in microphones:
        print(
            f"[{microphone['id']}] "
            f"{microphone['name']}"
        )

    if not microphones:
        print("No microphones detected.")
        return

    print("\nMONA is ready.")
    input("Press ENTER to start recording...")

    print("\nListening for 5 seconds...")

    audio = record_audio(duration=5)

    print("Recording complete.")
    print("Transcribing audio...")

    result = transcribe_audio(audio)

    print("\n========== TRANSCRIPTION ==========\n")
    print(result["text"])

    print("\n====================================\n")


if __name__ == "__main__":
    main()
