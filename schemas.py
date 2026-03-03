from pydantic import BaseModel, Field
from typing import List
from datetime import datetime

class RawData(BaseModel):
    id: int
    value: float
    category: str

class IntegrityReport(BaseModel):
    is_valid: bool
    processed_at: datetime = Field(default_factory=datetime.utcnow)
    errors: List[str] = []
    numeric_sanity: bool = True

class DataSummary(BaseModel):
    count: int
    average: float
    integrity: IntegrityReport
