import asyncio

from app.intelligence.ai_engine import process_message
from app.audio.speech import speak


async def process_input(text: str, source: str):
    if not isinstance(text, str) or not text.strip():
        return {
            "success": False,
            "input": {
                "text": "",
                "source": source
            },
            "response": {
                "intent": "unknown",
                "message": "I didn't receive any input."
            }
        }

    cleaned_text = text.strip()

    result = await process_message(cleaned_text)

    speech_result = {
        "success": False,
        "message": "No speech generated."
    }

    response_message = result.get("message", "")

    if response_message:
        try:
            await asyncio.to_thread(speak, response_message)

            speech_result = {
                "success": True,
                "message": "Speech playback completed."
            }

        except Exception as error:
            speech_result = {
                "success": False,
                "message": str(error)
            }

    return {
        "success": result["success"],
        "input": {
            "text": cleaned_text,
            "source": source
        },
        "response": result,
        "speech": speech_result
    }
