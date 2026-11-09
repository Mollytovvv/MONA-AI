from app.intelligence.command_engine import process_command
from app.intelligence.prompts import MONA_SYSTEM_PROMPT
from app.intelligence.providers.ollama_provider import generate_response
from app.intelligence.conversation import get_history, save_message


async def process_message(text: str):
    command_result = process_command(text)

    if command_result["success"]:
        return command_result

    if command_result["intent"] == "launch_application":
        return command_result

    session_id = "personal"

    history = get_history(session_id)

    try:
        answer = await generate_response(
            prompt=text,
            system_prompt=MONA_SYSTEM_PROMPT,
            history=history
        )

        save_message(session_id, "user", text)
        save_message(session_id, "assistant", answer)

        return {
            "success": True,
            "intent": "conversation",
            "message": answer
        }

    except RuntimeError as error:
        return {
            "success": False,
            "intent": "ai_error",
            "message": str(error)
        }
