from fastapi import APIRouter
from app.services.ai_service import generate_response

router = APIRouter()

@router.get("/test-ai")
def test_ai():
    response = generate_response("Say hello.")
    return {
        "response": response
    }