import re

from app.tools.applications import (
    launch_application,
    get_application_registry
)


APPLICATION_ALIASES = {
    "spotify": [
        "spotify"
    ],
    "notepad": [
        "notepad",
        "text editor"
    ],
    "calculator": [
        "calculator",
        "calc"
    ],
    "explorer": [
        "file explorer",
        "windows explorer",
        "explorer"
    ],
    "paint": [
        "paint",
        "microsoft paint",
        "mspaint"
    ],
    "vscode": [
        "visual studio code",
        "vs code",
        "vscode",
        "code editor"
    ]
}


LAUNCH_VERBS = [
    "open",
    "launch",
    "start",
    "run",
    "execute"
]


def normalize_command(command: str) -> str:
    command = command.lower().strip()
    command = re.sub(r"[^\w\s]", " ", command)
    command = re.sub(r"\s+", " ", command)

    command = re.sub(
        r"^(hey\s+)?mona[\s,]*",
        "",
        command
    )

    return command.strip()


def identify_application(command: str):
    for app_id, aliases in APPLICATION_ALIASES.items():
        for alias in aliases:
            pattern = rf"\b{re.escape(alias)}\b"

            if re.search(pattern, command):
                return app_id

    return None


def process_command(command: str):
    if not command or not command.strip():
        return {
            "success": False,
            "intent": "unknown",
            "message": "I didn't receive a command."
        }

    normalized = normalize_command(command)

    application_id = identify_application(normalized)

    if application_id is None:
        return {
            "success": False,
            "intent": "unknown",
            "message": "I couldn't identify the application you want to open."
        }

    has_launch_verb = any(
        re.search(rf"\b{verb}\b", normalized)
        for verb in LAUNCH_VERBS
    )

    if not has_launch_verb:
        return {
            "success": False,
            "intent": "unknown",
            "message": "I recognized the application, but I don't understand the requested action."
        }

    applications = get_application_registry()

    if application_id not in applications:
        return {
            "success": False,
            "intent": "unknown",
            "message": "That application is not registered."
        }

    try:
        result = launch_application(application_id)

        return {
            "success": True,
            "intent": "launch_application",
            "message": f"Opening {result['application']}.",
            "action": result
        }

    except (ValueError, FileNotFoundError) as error:
        return {
            "success": False,
            "intent": "launch_application",
            "message": str(error)
        }

    except OSError:
        return {
            "success": False,
            "intent": "launch_application",
            "message": "Windows could not launch the requested application."
        }
