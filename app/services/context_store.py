context_store = {
    "merchant": {},
    "category": {},
    "customer": {},
    "trigger": {}
}


def save_context(context_type: str, context_id: str, version: int, data: dict):
    existing = context_store[context_type].get(context_id)

    # First time storing this context
    if existing is None:
        context_store[context_type][context_id] = {
            "version": version,
            "data": data
        }
        return True

    current_version = existing["version"]

    # Ignore duplicate version
    if version == current_version:
        return True

    # Reject older version
    if version < current_version:
        return False

    # Replace with newer version
    context_store[context_type][context_id] = {
        "version": version,
        "data": data
    }

    return True


def get_context(context_type: str, context_id: str):
    context = context_store[context_type].get(context_id)

    if context is None:
        return None

    return context["data"]


def get_all_context():
    return context_store
def get_context_by_id(context_type: str, context_id: str):
    context = context_store.get(context_type, {}).get(context_id)

    if context is None:
        return None

    return context["data"]