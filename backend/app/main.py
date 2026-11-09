from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.system import router as system_router
from app.api.routes.applications import router as applications_router

from app.api.routes.assistant import router as assistant_router
from app.api.routes.audio import router as audio_router


app = FastAPI(
    title="MONA AI",
    description="Multimodal Orchestrated Neural Assistant",
    version="0.3.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(system_router)
app.include_router(applications_router)
app.include_router(assistant_router)
app.include_router(audio_router)


@app.get("/")
async def root():
    return {
        "name": "MONA AI",
        "message": "Hello! MONA is online.",
        "status": "operational"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "MONA AI Backend"
    }
