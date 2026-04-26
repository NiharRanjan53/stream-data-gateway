from .base_consumer import BaseConsumer

class CleaningConsumer(BaseConsumer):
    def __init__(self, group_id: str = "cleaning-group"):
        # We pass the specific topic and group to the parent
        super().__init__(topic="raw-document-ingested", group_id=group_id)

    def handle_message(self, data: dict):
        # TECH FOCUS: This is where your 'Large and Complex' cleaning code goes
        job_id = data.get("job_id")
        files = data.get("files")
        
        print(f"🛠️  Cleaning data for Job: {job_id}...")
        # Call your Cleaning Service here
        # result = self.cleaning_service.run(files)