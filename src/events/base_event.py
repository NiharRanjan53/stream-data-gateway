from pydantic import BaseModel, Field
from datetime import datetime, timezone
from typing import Optional

class MroBaseEvent(BaseModel):
    job_id: str
    # Setting a default value makes it 'Optional' during initialization
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))