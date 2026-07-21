from fastapi import APIRouter
from datetime import datetime, UTC
from app.config import (
    TEAM_NAME,
    TEAM_MEMBER,
    CONTACT_EMAIL,
    MODEL,
    APPROACH,
    VERSION
)

router = APIRouter()

@router.get("/v1/metadata")
def metadata():
    return {
        "team_name": TEAM_NAME,
        "team_members": [TEAM_MEMBER],
        "model": MODEL,
        "approach": APPROACH,
        "contact_email": CONTACT_EMAIL,
        "version": VERSION,
        "submitted_at": datetime.now(UTC).isoformat()
    }