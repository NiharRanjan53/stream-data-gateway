from botocore.exceptions import ClientError
from typing import List
from fastapi import UploadFile

from src.infra.s3_client import get_s3_client
from src.infra.config import settings

class S3Service:
    def __init__(self):
        try:
            self.s3 = get_s3_client()
            self.bucket = settings.S3_BUCKET
        except Exception as e:
            print(f"CRITICAL: S3 Client Init Failed: {e}")
            raise

    def upload_files(self, files: List[UploadFile], job_id: str) -> List[str]:
        uploaded_paths = []
        for file in files:
            key = f"raw/{job_id}/{file.filename}"
            try:
                # Reset file pointer to the beginning before upload
                file.file.seek(0)
                
                self.s3.upload_fileobj(
                    file.file,
                    self.bucket,
                    key,
                    ExtraArgs={"ContentType": file.content_type}
                )
                uploaded_paths.append(key)
            except ClientError as e:
                print(f"AWS ClientError for {file.filename}: {e}")
                raise
            except Exception as e:
                print(f"General Error uploading {file.filename}: {e}")
                raise

        print("Files uploaded successfully to S3")
        return uploaded_paths