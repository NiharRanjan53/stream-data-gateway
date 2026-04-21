from pydantic import BaseModel
from typing import List
from datetime import datetime


class RawDocumentIngestedEvent(BaseModel):
    event_type: str = "RawDocumentIngested"
    job_id: str
    files: List[str]
    file_count: int
    timestamp: datetime