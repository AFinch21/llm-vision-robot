import uuid
from datetime import datetime
from typing import Deque, List, Optional, Tuple

from pydantic import BaseModel, Field


class PlanStep(BaseModel):
    step_id: uuid.UUID = Field(default_factory=uuid.uuid4)
    step_num: int
    action: str

class ActionPlan(BaseModel):
    plan_id: uuid.UUID = Field(default_factory=uuid.uuid4)
    task: str
    steps: List[PlanStep] = []

class ImageDecisionRequest(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    image: str
    instruction: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class ImageDecisionResponse(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    decision: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)