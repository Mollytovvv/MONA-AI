from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.core.input_processor import process_input


router = APIRouter(
    prefix="/api/assistant",
    tags=["MONA Assistant"]
)


class CommandRequest(BaseModel):
    command: str = Field(
        min_length=1,
        max_length=500
    )


@router.post("/command")
async def execute_command(request: CommandRequest):
    return await process_input(
        text=request.command,
        source="text"
    )
