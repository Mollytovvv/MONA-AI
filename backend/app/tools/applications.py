import os
import shutil
import subprocess
import winreg
from pathlib import Path


def get_application_registry():
    windows_dir = Path(os.environ.get("WINDIR", r"C:\Windows"))

    return {
        "notepad": {
            "name": "Notepad",
            "command": [str(windows_dir / "System32" / "notepad.exe")]
        },
        "calculator": {
            "name": "Calculator",
            "command": [str(windows_dir / "System32" / "calc.exe")]
        },
        "explorer": {
            "name": "File Explorer",
            "command": [str(windows_dir / "explorer.exe")]
        },
        "paint": {
            "name": "Paint",
            "command": [str(windows_dir / "System32" / "mspaint.exe")]
        },
        "vscode": {
            "name": "Visual Studio Code",
            "command": ["code"]
        },
        "spotify": {
            "name": "Spotify",
            "uri": "spotify:"
        }
    }


def is_uri_handler_available(scheme):
    try:
        with winreg.OpenKey(
            winreg.HKEY_CLASSES_ROOT,
            rf"{scheme}\shell\open\command"
        ):
            return True
    except FileNotFoundError:
        return False


def get_available_applications():
    applications = get_application_registry()
    available = []

    for app_id, application in applications.items():
        if "uri" in application:
            is_available = is_uri_handler_available(
                application["uri"].split(":")[0]
            )
        else:
            command = application["command"]
            executable = command[0]

            is_available = (
                os.path.isfile(executable)
                or shutil.which(executable) is not None
            )

        if is_available:
            available.append({
                "id": app_id,
                "name": application["name"],
                "available": True
            })

    return available


def launch_application(app_id: str):
    applications = get_application_registry()

    if app_id not in applications:
        raise ValueError("Application is not in the approved registry.")

    application = applications[app_id]

    if "uri" in application:
        try:
            os.startfile(application["uri"])

        except OSError as error:
            raise FileNotFoundError(
                f"Unable to launch {application['name']}: {error}"
            ) from error

        return {
            "application": application["name"],
            "application_id": app_id,
            "process_id": None,
            "status": "launch_requested"
        }

    command = application["command"]
    executable = command[0]

    if not os.path.isfile(executable) and not shutil.which(executable):
        raise FileNotFoundError(
            f"{application['name']} is not installed or could not be located."
        )

    process = subprocess.Popen(
        command,
        shell=False,
        close_fds=True
    )

    return {
        "application": application["name"],
        "application_id": app_id,
        "process_id": process.pid,
        "status": "launched"
    }
