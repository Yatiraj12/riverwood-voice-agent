"""
Groq LLM Service
Handles interaction with Groq API
"""

import os
from groq import Groq

from app.agents.prompts import SYSTEM_PROMPT

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_response(prompt: str) -> str:
    """
    Send prompt to Groq LLM and return response
    """

    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        return completion.choices[0].message.content

    except Exception as e:
        return f"LLM Error: {str(e)}"