"""
Voice input API endpoint
"""

from fastapi import APIRouter, UploadFile, File
from app.services.stt_service import speech_to_text
from app.services.tts_service import text_to_speech
from app.utils.audio_utils import save_audio_file
from app.agents.riverwood_agent import riverwood_agent
from app.models.response_models import VoiceResponse

router = APIRouter()


@router.post("/voice", response_model=VoiceResponse)
async def voice_chat(user_id: str, audio: UploadFile = File(...)):
    """
    Voice conversation endpoint
    """

    # save audio
    audio_path = await save_audio_file(audio)

    # speech → text
    transcription = speech_to_text(audio_path)

    # run agent
    result = riverwood_agent(
        user_id=user_id,
        query=transcription,
        language=language
    )

    answer = result["answer"]

    # text → speech
    audio_output = await text_to_speech(answer, language)

    return VoiceResponse(
        transcription=transcription,
        answer=answer,
        audio_url=audio_output
    )