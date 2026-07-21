from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.models.schemas import ContextRequest, ContextResponse
from app.services.context_store import save_context

router = APIRouter()


@router.post("/v1/context", response_model=ContextResponse)
def load_context(request: ContextRequest):

    scope = request.scope.lower()

    if scope not in ["merchant", "category", "customer", "trigger"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid scope"
        )

    stored = save_context(
    context_type=scope,
    context_id=request.context_id,
    version=request.version,
    data=request.payload
)
    if not stored:
        raise HTTPException(
        status_code=409,
        detail="Stale version received"
    )

    return ContextResponse(
        accepted=True,
        ack_id=f"ack_{request.context_id}_v{request.version}",
        stored_at=datetime.utcnow().isoformat()
    )