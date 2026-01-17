from database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime,Text, Float
from datetime import datetime


# Create table for database
class Evaluation(Base):
    __tablename__ = 'evaluation'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    attributes = Column(Text)
    decision = Column(String, nullable = False)
    score = Column(Float, nullable = False)
    reasons = Column(Text)
    rules_triggered = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

 