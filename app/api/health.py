import time

from fastapi import APIRouter

from app.services.context_store import get_all_context

router = APIRouter()

START_TIME = time.time()


@router.get("/v1/healthz")
def health_check():
    contexts = get_all_context()

    return {
        "status": "ok",
        "uptime_seconds": int(time.time() - START_TIME),
        "contexts_loaded": {
            "merchant": len(contexts["merchant"]),
            "customer": len(contexts["customer"]),
            "category": len(contexts["category"]),
            "trigger": len(contexts["trigger"])
        }
    }