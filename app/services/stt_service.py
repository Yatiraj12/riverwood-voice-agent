"""
Speech-to-Text Service
Uses Groq Whisper API for transcription
"""

import os
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def speech_to_text(audio_path: str) -> str:
    """
    Convert audio file to text using Groq Whisper
    """

    try:
        with open(audio_path, "rb") as audio_file:

            transcription = client.audio.transcriptions.create(
                file=audio_file,
                model="whisper-large-v3-turbo"
            )

        return transcription.text

    except Exception as e:
        return f"STT Error: {str(e)}"