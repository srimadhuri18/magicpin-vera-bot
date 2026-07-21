conversation_store = {}


def add_message(conversation_id: str, role: str, message: str):
    conversation_store.setdefault(conversation_id, []).append(
        {
            "role": role,
            "message": message
        }
    )


def get_history(conversation_id: str):
    return conversation_store.get(conversation_id, [])