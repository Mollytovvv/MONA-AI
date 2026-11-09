import httpx


OLLAMA_URL = "http://127.0.0.1:11434"
MODEL = "qwen2.5:1.5b"


async def generate_response(
    prompt: str,
    system_prompt: str = "",
    history: list = None
):
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    if history:
        messages.extend(history)

    messages.append({
        "role": "user",
        "content": prompt
    })

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "keep_alive": "10m",
        "options": {
            "temperature": 0.7,
            "num_predict": 256
        }
    }

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                f"{OLLAMA_URL}/api/chat",
                json=payload
            )

            response.raise_for_status()
            result = response.json()

            return result["message"]["content"].strip()

    except httpx.ConnectError:
        raise RuntimeError(
            "MONA cannot connect to Ollama. Make sure Ollama is running."
        )

    except httpx.TimeoutException:
        raise RuntimeError(
            "MONA's AI model took too long to respond."
        )

    except httpx.HTTPStatusError as error:
        raise RuntimeError(
            f"Ollama returned an error: {error.response.text}"
        )
