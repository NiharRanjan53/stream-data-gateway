import uuid
from typing import List
from fastapi import UploadFile
from datetime import datetime

from src.services.validation_service import validate_files
from src.services.s3_service import S3Service
from src.producers.kafka_producer import KafkaProducerService
from src.events.raw_document_event import RawDocumentIngestedEvent

class UploadService:

    def __init__(self):
        self.s3_service = S3Service()
        self.kafka_producer = KafkaProducerService()

    async def handle_upload(self, files: List[UploadFile]):
        job_id = str(uuid.uuid4())

        try:
            # Step 1: Validate files
            validate_files(files)
            print("Files validated successfully")
            # Step 2: Upload to S3
            s3_paths = self.s3_service.upload_files(files, job_id)
            print("Files uploaded successfully")
            
            # Step 3 (next): Kafka event
            event = RawDocumentIngestedEvent(
                job_id=job_id,
                files=s3_paths,
                file_count=len(files),
                timestamp=datetime.now()
            )

            # Step 4: Send to Kafka
            self.kafka_producer.send_event("raw-document-ingested", event.dict())
            print("Event sent successfully")

            return {
                "job_id": job_id,
                "files": s3_paths
            }

        except Exception as e:
            # (optional) you can log here
            raise