from pydantic import BaseModel
from typing import Any, Dict,Optional


class ContextRequest(BaseModel):
    scope: str
    context_id: str
    version: int
    payload: Dict[str, Any]
    delivered_at: str

class ContextResponse(BaseModel):
    accepted: bool
    ack_id: str
    stored_at: str

from typing import List

class TickRequest(BaseModel):
    now: str
    available_triggers: List[str] = []

from typing import Optional
from pydantic import BaseModel


class ReplyRequest(BaseModel):
    conversation_id: str
    merchant_id: Optional[str] = None
    customer_id: Optional[str] = None

    from_role: str
    message: str
    received_at: str
    turn_number: int