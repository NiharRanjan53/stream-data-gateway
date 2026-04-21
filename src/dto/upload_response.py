from pydantic import BaseModel, Field
from typing import List, Optional

class UploadResponse(BaseModel):
    status: str = Field(..., example="success")
    message: str = Field(..., example="Files uploaded successfully. Processing started.")
    job_id: str = Field(..., example="uuid-12345")
    files: List[str] = Field(..., description="List of filenames successfully received")
