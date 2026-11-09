from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.tools.applications import (
    get_available_applications,
    launch_application
)


router = APIRouter(
    prefix="/api/applications",
    tags=["Desktop Control"]
)


class LaunchRequest(BaseModel):
    application_id: Literal[
        "notepad",
        "calculator",
        "explorer",
        "paint",
        "vscode",
        "spotify"
    ]


@router.get("/")
def list_applications():
    return {
        "success": True,
        "data": get_available_applications()
    }


@router.post("/launch")
def launch_app(request: LaunchRequest):
    try:
        result = launch_application(request.application_id)

        return {
            "success": True,
            "data": result
        }

    except (ValueError, FileNotFoundError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except OSError as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to launch application: {str(error)}"
        )
