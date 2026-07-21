from fastapi import APIRouter
from app.services.context_store import context_store

router = APIRouter()


@router.get("/debug/context")
def show_context():
    return context_store