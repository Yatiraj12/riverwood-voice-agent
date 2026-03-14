"""
Text-to-Speech Service
Generates speech audio from text
"""
import uuid
import edge_tts

EN_VOICE = "en-IN-PrabhatNeural"
HI_VOICE = "hi-IN-MadhurNeural"


async def text_to_speech(text: str, language: str = "en"):

    if language == "hi":
        voice = HI_VOICE
    else:
        voice = EN_VOICE

    file_name = f"recordings/{uuid.uuid4()}.mp3"

    communicate = edge_tts.Communicate(text, voice)

    await communicate.save(file_name)

    return file_name