from pydantic import BaseModel
from typing import Dict, Any, List

# Schema
# Defines what data the client must send
class EvaluateRequest(BaseModel):
    user_id: str
    attributes: Dict[str, Any]


# Defines what the decision engine returns
class EvaluateResponse(BaseModel):
    decision: str
    score: float
    reasons: List[str]
    rules_triggered: List[str]
