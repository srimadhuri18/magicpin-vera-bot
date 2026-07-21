from fastapi import APIRouter, HTTPException

from app.models.schemas import ReplyRequest
from app.services.ai_service import generate_response
from app.services.context_store import get_context
from app.services.prompt_builder import build_prompt
from app.services.logger import logger
from app.services.conversation_store import (
    add_message,
    get_history,
)
from app.constants import MERCHANT, CUSTOMER, CATEGORY

router = APIRouter()

AUTO_REPLY_PATTERNS = [
    "thank you for contacting",
    "we will get back to you",
    "our team will respond shortly",
    "currently unavailable",
    "this is an automated message",
]


@router.post("/v1/reply")
def reply(request: ReplyRequest):
    # Retrieve stored contexts
    merchant = (
        get_context(MERCHANT, request.merchant_id)
        if request.merchant_id
        else {}
    )

    customer = (
        get_context(CUSTOMER, request.customer_id)
        if request.customer_id
        else {}
    )

    # Derive category from merchant
    category = {}
    category_slug = None

    if merchant:
        category_slug = merchant.get("category_slug")

    if category_slug:
        category = get_context(CATEGORY, category_slug)

    # Trigger is unavailable in /v1/reply
    trigger = {}

    # Save conversation history
    add_message(
        request.conversation_id,
        request.from_role,
        request.message,
    )

    history = get_history(request.conversation_id)

    conversation = "\n".join(
        [
            f"{msg['role']}: {msg['message']}"
            for msg in history
        ]
    )

    # Build prompt
    prompt = build_prompt(
        merchant,
        customer,
        category,
        trigger,
        f"""
Conversation History:
{conversation}

Latest Message:
{request.message}
""",
    )

    logger.info(f"Conversation ID: {request.conversation_id}")
    logger.info(f"User Message: {request.message}")

    message = request.message.lower()

    # Merchant wants to stop
    if "stop" in message or "unsubscribe" in message:
        return {
            "action": "end",
            "rationale": "Merchant requested to stop the conversation.",
        }

    # Detect auto replies
    if any(pattern in message for pattern in AUTO_REPLY_PATTERNS):
        return {
            "action": "wait",
            "wait_seconds": 86400,
            "rationale": "Detected an automated reply.",
        }

    try:
        # Generate AI response
        response = generate_response(prompt)

        logger.info("AI response generated successfully.")

        return {
            "action": "send",
            "body": response,
            "cta": "open_ended",
            "rationale": "Generated using available conversation context.",
        }

    except Exception as e:
        logger.error(str(e))

        raise HTTPException(
            status_code=500,
            detail=f"AI service error: {str(e)}",
        )