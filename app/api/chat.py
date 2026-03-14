from fastapi import APIRouter
from app.models.request_models import ChatRequest
from app.agents.riverwood_agent import riverwood_agent
from app.services.tts_service import text_to_speech

router = APIRouter()


@router.post("/chat")
async def chat(request: ChatRequest):

    result = riverwood_agent(
        user_id=request.user_id,
        query=request.message,
        language=request.language
    )

    answer = result["answer"]

    audio_file = await text_to_speech(answer, request.language)

    return {
        "answer": answer,
        "audio_url": audio_file
    }