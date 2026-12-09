from app.services.memory import (
    save_message,
    get_history,
    clear_history
)

session_id = "test-session-001"

save_message(session_id, "user", "Hello!")
save_message(session_id, "assistant", "Hi! How can I help?")

history = get_history(session_id)

print(history)

clear_history(session_id)