
from pydantic import BaseModel, Field
from typing import List, Optional

class UploadRequest(BaseModel):
    """
    Used for pre-validation or metadata submission 
    before the heavy multipart upload occurs.
    """
    filenames: List[str]