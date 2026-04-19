import uuid
from typing import List
from fastapi import UploadFile

from src.services.validation_service import validate_files


class UploadService:

    async def handle_upload(self, files: List[UploadFile]):
        job_id = str(uuid.uuid4())

        try:
            # Step 1: Validate
            validate_files(files)

            return {
                "job_id": job_id,
                "files": ["s3://path/to/file1", "s3://path/to/file2"]
            }

        except Exception as e:
            raise