from app.services.llm_service import generate_response
from app.rag.retriever import retrieve_documents
from app.services.memory_service import add_message, get_conversation


def riverwood_agent(user_id: str, query: str, language: str = "en"):

    # store user query
    add_message(user_id, "user", query)

    # retrieve relevant docs
    docs = retrieve_documents(query)

    context = "\n".join(docs)

    # get conversation history
    history = get_conversation(user_id)

    history_text = ""

    for msg in history[-6:]:  # last 6 messages
        history_text += f"{msg['role']}: {msg['content']}\n"

    # language instruction
    if language == "hi":
        lang_instruction = "Respond ONLY in Hindi."
    else:
        lang_instruction = "Respond in English."

    prompt = f"""
You are the official AI assistant for Riverwood Estate.

{lang_instruction}

Use the provided context and conversation history to answer the question.

Conversation History:
{history_text}

Knowledge Context:
{context}

User Question:
{query}

Answer clearly based on the context and conversation.
"""

    answer = generate_response(prompt)

    add_message(user_id, "assistant", answer)

    return {
        "answer": answer,
        "context": docs
    }