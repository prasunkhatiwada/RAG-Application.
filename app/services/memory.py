
import json

from app.services.redis_service import redis_client

MEMORY_TTL = 86400  # 24 hours


def save_message(session_id: str, role: str, content: str):

    if role not in ["user", "assistant"]:
        raise ValueError("Invalid message role")

    if not session_id.strip() or not content.strip():
        raise ValueError("Session ID and content cannot be empty")

    key = f"chat:{session_id}"

    message = {
        "role": role,
        "content": content
    }

    redis_client.rpush(key, json.dumps(message))
    redis_client.expire(key, MEMORY_TTL)


def get_history(session_id: str):

    key = f"chat:{session_id}"

    messages = redis_client.lrange(key, 0, -1)

    return [
        json.loads(message)
        for message in messages
    ]


def clear_history(session_id: str):

    redis_client.delete(f"chat:{session_id}")
