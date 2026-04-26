from botocore.exceptions import ClientError
from typing import List
from fastapi import UploadFile

from src.infra.s3_client import get_s3_client
from src.infra.config import settings

class S3Service:
    def __init__(self):
        try:
            self.s3 = get_s3_client()
            self.raw_bucket = settings.S3_BUCKET
            self.clean_bucket = settings.S3_BUCKET
        except Exception as e:
            print(f"CRITICAL: S3 Client Init Failed: {e}")
            raise

    # --- 1. UPLOAD RAW (Used by FastAPI) ---
    def upload_files(self, files: List[UploadFile], job_id: str) -> List[str]:
        uploaded_paths = []
        for file in files:
            key = f"raw/{job_id}/{file.filename}"
            try:
                file.file.seek(0)
                self.s3.upload_fileobj(
                    file.file,
                    self.raw_bucket,
                    key,
                    ExtraArgs={"ContentType": file.content_type}
                )
                uploaded_paths.append(key)
            except Exception as e:
                print(f"Error uploading {file.filename}: {e}")
                raise
        return uploaded_paths

    # --- 2. DOWNLOAD RAW (Used by Cleaner Consumer) ---
    def download_file(self, s3_key: str) -> bytes:
        """Downloads a file from the raw bucket into memory."""
        try:
            response = self.s3.get_object(Bucket=self.raw_bucket, Key=s3_key)
            return response['Body'].read()
        except ClientError as e:
            print(f"Error downloading {s3_key}: {e}")
            raise

    # --- 3. UPLOAD CLEANED (Used by Cleaner Consumer) ---
    def upload_cleaned_content(self, csv_content: str, job_id: str, filename: str) -> str:
        """Uploads cleaned CSV string to the clean bucket."""
        # Convert filename from .xlsx to .csv
        clean_filename = filename.rsplit('.', 1)[0] + ".csv"
        key = f"cleaned/{job_id}/{clean_filename}"
        
        try:
            self.s3.put_object(
                Bucket=self.clean_bucket,
                Key=key,
                Body=csv_content,
                ContentType="text/csv"
            )
            return key
        except ClientError as e:
            print(f"Error uploading clean file {key}: {e}")
            raise