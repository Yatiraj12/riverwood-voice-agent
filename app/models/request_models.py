"""
Request models for Riverwood Voice Agent
"""

from pydantic import BaseModel


class ChatRequest(BaseModel):
    """
    Text chat request
    """
    user_id: str
    message: str
    language: str = "en"


class VoiceRequest(BaseModel):
    """
    Voice request metadata
    (audio file will come via UploadFile)
    """
    user_id: str