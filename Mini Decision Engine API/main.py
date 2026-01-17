from fastapi import FastAPI,Depends
import json

from engine import evaluate_input
from sqlalchemy.orm import Session
from schema import EvaluateRequest, EvaluateResponse
from database import Base, engine, SessionLocal
from models import Evaluation

from pydantic import BaseModel
from typing import Dict, Any
from typing import Annotated, Optional

# Create FastAPI app
app = FastAPI(
    title="Mini Decision Engine API",
    description="Rule-based credit card pre-approval decision engine"
    
)

# Create DB
Base.metadata.create_all(bind=engine)

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session,Depends(get_db)]

# Request schema
class EvaluateRequest(BaseModel):
    user_id: str
    attributes: Dict[str, Any]

# POST /evaluate endpoint
@app.post("/evaluate", response_model=EvaluateResponse)
def evaluate(payload: EvaluateRequest, db: db_dependency):
    """
    Evaluate credit card pre-approval eligibility
    based on rule-based decision engine.
    """
    result = evaluate_input(payload.attributes)
    evaluation = Evaluation(
        user_id=payload.user_id,
        attributes=json.dumps(payload.attributes),
        decision=result["decision"],
        score=result["score"],
        reasons=json.dumps(result["reasons"]),
        rules_triggered=json.dumps(result["rules_triggered"])
    )

    db.add(evaluation)
    db.commit()
    return result
