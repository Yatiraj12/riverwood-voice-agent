"""
Application configuration
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = "Riverwood Voice Agent"
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")


settings = Settings()