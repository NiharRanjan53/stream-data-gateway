from pydantic import BaseModel, Field
from typing import List, Optional

class UploadErrorResponse(BaseModel):
    status: str = Field(default="error")
    message: str
    # Optional field specifically for missing-file logic
    missing_files: Optional[List[str]] = None