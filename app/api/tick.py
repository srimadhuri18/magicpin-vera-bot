from fastapi import APIRouter

from app.models.schemas import TickRequest
from app.services.context_store import get_context_by_id
from app.services.ai_service import generate_response
from app.services.prompt_builder import build_prompt

router = APIRouter()


@router.post("/v1/tick")
def tick(request: TickRequest):

    actions = []

    for trigger_id in request.available_triggers:

        trigger = get_context_by_id("trigger", trigger_id)

        if trigger is None:
            continue

        merchant_id = trigger.get("merchant_id")

        merchant = get_context_by_id("merchant", merchant_id)

        if merchant is None:
            continue

        category_slug = merchant.get("category_slug")

        category = get_context_by_id("category", category_slug)

        if category is None:
            continue

        customer = None

        prompt = build_prompt(
            merchant,
            customer,
            category,
            trigger,
            "Generate one proactive engagement message."
        )

        body = generate_response(prompt)

        actions.append(
            {
                "conversation_id": f"conv_{merchant_id}_{trigger_id}",
                "merchant_id": merchant_id,
                "customer_id": None,
                "send_as": "vera",
                "trigger_id": trigger_id,
                "body": body,
                "cta": "open_ended",
                "suppression_key": trigger.get("suppression_key", ""),
                "rationale": "Generated using merchant, category and trigger context."
            }
        )

    return {
        "actions": actions
    }