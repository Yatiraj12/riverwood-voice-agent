"""
FastAPI application entrypoint
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.config import settings

from app.api.chat import router as chat_router
from app.api.voice import router as voice_router
from app.api.health import router as health_router


app = FastAPI(
    title=settings.APP_NAME
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# register routes
app.include_router(chat_router)
app.include_router(voice_router)
app.include_router(health_router)


# serve static frontend files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# serve generated voice recordings
app.mount("/recordings", StaticFiles(directory="recordings"), name="recordings")


@app.get("/")
def root():
    return FileResponse("app/static/index.html")