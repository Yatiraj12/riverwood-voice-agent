"""
Audio utility functions
"""

import os
import uuid
from fastapi import UploadFile


AUDIO_UPLOAD_DIR = "recordings"

os.makedirs(AUDIO_UPLOAD_DIR, exist_ok=True)


async def save_audio_file(audio_file: UploadFile) -> str:
    """
    Save uploaded audio file and return file path
    """

    try:
        file_extension = audio_file.filename.split(".")[-1]
        filename = f"{uuid.uuid4()}.{file_extension}"

        filepath = os.path.join(AUDIO_UPLOAD_DIR, filename)

        with open(filepath, "wb") as buffer:
            content = await audio_file.read()
            buffer.write(content)

        return filepath

    except Exception as e:
        raise Exception(f"Audio save error: {str(e)}")