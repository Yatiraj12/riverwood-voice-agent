"""
Conversation Memory Service
Stores chat history in memory
"""

from collections import defaultdict

# user_id -> list of messages
conversation_store = defaultdict(list)


def add_message(user_id: str, role: str, content: str):
    """
    Add message to memory
    """

    conversation_store[user_id].append({
        "role": role,
        "content": content
    })


def get_conversation(user_id: str):
    """
    Retrieve conversation history
    """

    return conversation_store[user_id]


def clear_conversation(user_id: str):
    """
    Clear memory for a user
    """

    conversation_store[user_id] = []