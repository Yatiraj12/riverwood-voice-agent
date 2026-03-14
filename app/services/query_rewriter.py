"""
Query Rewriting Service
Improves RAG retrieval for follow-up questions
"""

from app.services.llm_service import generate_response
from app.services.memory_service import get_conversation


def rewrite_query(user_id, query):

    history = get_conversation(user_id)

    conversation = ""

    for msg in history[-4:]:
        conversation += f"{msg['role']}: {msg['content']}\n"

    prompt = f"""
You are a search query rewriting assistant.

Rewrite the user's latest question into a clear standalone query
that can be used for knowledge retrieval.

Conversation history:
{conversation}

User question:
{query}

Rewritten search query:
"""

    rewritten = generate_response(prompt)

    return rewritten.strip()