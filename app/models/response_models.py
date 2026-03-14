"""
Response models for Riverwood Voice Agent
"""

from pydantic import BaseModel
from typing import List, Optional


class ChatResponse(BaseModel):
    """
    Text response from agent
    """
    answer: str
    context: Optional[List[str]] = None


class VoiceResponse(BaseModel):
    """
    Voice response containing transcription and audio reply
    """
    transcription: str
    answer: str
    audio_url: Optional[str] = None


class HealthResponse(BaseModel):
    """
    Health check response
    """
    status: str