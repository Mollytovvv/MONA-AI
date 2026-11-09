import pyttsx3


def main():
    engine = pyttsx3.init("sapi5")

    # MONA speech settings
    engine.setProperty("rate", 165)
    engine.setProperty("volume", 1.0)

    # Display available voices
    voices = engine.getProperty("voices")

    print("\n========== MONA VOICE SELECTOR ==========\n")

    for index, voice in enumerate(voices):
        print(f"[{index}] {voice.name}")
        print(f"    ID: {voice.id}\n")

    if not voices:
        print("No Windows voices were found.")
        return

    # Select voice
    while True:
        try:
            selection = int(input("Select MONA's voice number: "))

            if 0 <= selection < len(voices):
                break

            print("Invalid voice number.")

        except ValueError:
            print("Please enter a valid number.")

    engine.setProperty("voice", voices[selection].id)

    print(f"\nSelected voice: {voices[selection].name}")

    # Test speech
    test_message = (
        "Hello! I am MONA, your personal artificial intelligence assistant. "
        "I am here to help you with your daily tasks, answer your questions, "
        "and make your computer experience better. "
        "How can I help you today?"
    )

    print("\nMONA is speaking...\n")

    engine.say(test_message)
    engine.runAndWait()

    print("Speech test completed.")


if __name__ == "__main__":
    main()
