from datetime import datetime, timezone
from src.services.cleaning_service import CleaningService
from src.producers.kafka_producer import KafkaProducerService
from src.consumers.base_consumer import BaseConsumer
from src.services.s3_service import S3Service
from src.events.processing_events import DataCleanedEvent
from src.events.processing_events import MroIngestionFailedEvent

class CleaningConsumer(BaseConsumer):
    def __init__(self, group_id: str = "mro-cleaning-group12"):
        super().__init__(topic="raw-document-ingested", group_id=group_id)
        self.cleaner = CleaningService()
        self.s3_manager = S3Service()
        self.producer = KafkaProducerService()

    def handle_message(self, data: dict):
        job_id = data.get("job_id")
        raw_files = data.get("files", [])
        cleaned_file_paths = []
        errors = []

        print(f"🛠️  Job {job_id}: Processing {len(raw_files)} files...")

        for s3_key in raw_files:
            filename = s3_key.split('/')[-1]
            
            # Step 1: Download from S3
            try:
                raw_content = self.s3_manager.download_file(s3_key)
            except Exception as e:
                errors.append({"file": filename, "reason": f"S3 Download Failed: {str(e)}"})
                continue

            # Step 2: Clean Data (Tech logic)
            if filename.endswith('.xlsx'):
                df, status = self.cleaner.clean_mro_data(raw_content, filename)
                
                if df is not None:
                    # Step 3: Save to Clean Bucket
                    clean_path = self.s3_manager.upload_cleaned_content(df.to_csv(index=False), job_id, filename)
                    cleaned_file_paths.append(clean_path)
                else:
                    errors.append({"file": filename, "reason": status})
            else:
                # PDF or other files: Just acknowledge them or move them if needed
                print(f"⏩ Skipping cleaning for non-excel file: {filename}")

        # Step 4: Final Event Dispatch
        self.dispatch_final_events(job_id, cleaned_file_paths, errors)

    def dispatch_final_events(self, job_id, cleaned_paths, errors):
        # Case A: Success (At least some files were cleaned)
        if cleaned_paths:
            cleaned_event = DataCleanedEvent(
                job_id=job_id,
                cleaned_files=cleaned_paths,
                status="READY_FOR_INVOICE",
                partial_failures=len(errors) > 0
                # timestamp is handled by MroBaseEvent default_factory
            )    
            self.producer.send_event("mro-data-cleaned", cleaned_event.model_dump(mode='json'))
            print(f"📤 DataCleaned event sent for {job_id}")

        # Case B: Inform about Failures (MroIngestionFailed)
        if errors:
            failure_event = MroIngestionFailedEvent(
                job_id=job_id,
                errors=errors,
                timestamp=datetime.now(timezone.utc)
            )
            self.producer.send_event("mro-status-updates", failure_event.model_dump(mode='json'))   
            print(f"⚠️  Failure event sent for {job_id} with {len(errors)} errors")