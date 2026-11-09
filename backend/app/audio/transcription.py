import time
import logging

from faster_whisper import WhisperModel


logger = logging.getLogger("mona.transcription")

_model = None


def get_transcription_model():
    global _model

    if _model is None:
        start_time = time.perf_counter()

        _model = WhisperModel(
            "base.en",
            device="cpu",
            compute_type="int8"
        )

        elapsed = time.perf_counter() - start_time
        logger.info("Whisper model loaded in %.2f seconds", elapsed)

    return _model


def transcribe_audio(audio):
    total_start = time.perf_counter()

    model = get_transcription_model()

    transcription_start = time.perf_counter()

    segments, information = model.transcribe(
        audio,
        language="en",
        vad_filter=True,
        beam_size=5
    )

    transcription = " ".join(
        segment.text.strip()
        for segment in segments
    ).strip()

    transcription_time = time.perf_counter() - transcription_start
    total_time = time.perf_counter() - total_start

    logger.info(
        "Transcription completed in %.2f seconds | Total: %.2f seconds",
        transcription_time,
        total_time
    )

    return {
        "text": transcription,
        "language": information.language,
        "language_probability": information.language_probability
    }
