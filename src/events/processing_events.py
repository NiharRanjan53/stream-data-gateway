from typing import List, Dict, Any
from pydantic import Field
from .base_event import MroBaseEvent

class DataCleanedEvent(MroBaseEvent):
    event_type: str = "DataCleaned"
    cleaned_files: List[str] = Field(default_factory=list)
    status: str = "READY_FOR_INVOICE"
    partial_failures: bool = False

class MroIngestionFailedEvent(MroBaseEvent):
    event_type: str = "MroIngestionFailed"
    # Using Field(default_factory=list) makes the schema more resilient
    errors: List[Dict[str, Any]] = Field(default_factory=list)