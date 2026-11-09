from fastapi import APIRouter, HTTPException, Query

from app.tools.system import (
    get_system_info,
    get_running_processes
)

router = APIRouter(
    prefix="/api/system",
    tags=["System Intelligence"]
)


@router.get("/info")
def system_info():
    try:
        return {
            "success": True,
            "data": get_system_info()
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to retrieve system information: {str(error)}"
        )


@router.get("/processes")
def system_processes(
    limit: int = Query(default=15, ge=1, le=100)
):
    try:
        processes = get_running_processes(limit)

        return {
            "success": True,
            "count": len(processes),
            "data": processes
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to retrieve running processes: {str(error)}"
        )
