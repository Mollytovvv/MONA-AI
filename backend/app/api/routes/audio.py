from fastapi import APIRouter, HTTPException

from app.audio.microphone import get_microphone_devices
from app.audio.recorder import recorder
from app.audio.transcription import transcribe_audio
from app.core.input_processor import process_input


router = APIRouter(
    prefix="/api/audio",
    tags=["MONA Audio"]
)


@router.get("/devices")
def audio_devices():
    try:
        return {
            "success": True,
            "data": get_microphone_devices()
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to retrieve microphones: {str(error)}"
        )


@router.post("/record/start")
def start_recording():
    try:
        return {
            "success": True,
            "data": recorder.start()
        }

    except RuntimeError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to start recording: {str(error)}"
        )


@router.post("/record/stop")
async def stop_recording():
    try:
        audio = recorder.stop()
        transcription = transcribe_audio(audio)

        assistant_result = await process_input(
            text=transcription["text"],
            source="voice"
        )

        return {
            "success": True,
            "data": {
                "transcription": transcription["text"],
                "language": transcription["language"],
                "language_probability": transcription["language_probability"],
                "assistant": assistant_result
            }
        }

    except RuntimeError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to process recording: {str(error)}"
        )


@router.get("/record/status")
def recording_status():
    return {
        "success": True,
        "data": recorder.get_status()
    }