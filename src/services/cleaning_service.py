import pandas as pd
import io
import boto3
from src.infra.config import settings

class CleaningService:
    def __init__(self):
        self.s3 = boto3.client('s3')
        self.clean_bucket = settings.S3_BUCKET

    def clean_mro_data(self, file_content, filename):
        """
        Tech focus: Identifying features and sanitizing data.
        """
        try:
            # 1. Load data into Pandas
            df = pd.read_excel(io.BytesIO(file_content))
            
            # 2. Tech Cleaning: Strip whitespace and drop completely empty rows
            # Use .map() for element-wise operations in newer Pandas
            df = df.map(lambda x: x.strip() if isinstance(x, str) else x)
            df.dropna(how='all', inplace=True)
            
            # 3. Feature Identification: Standardize column names for Java service
            # Example: Ensure 'Material_Cost' is a float
            if 'Material_Cost' in df.columns:
                df['Material_Cost'] = pd.to_numeric(df['Material_Cost'], errors='coerce').fillna(0.0)

            return df, "SUCCESS"
        except Exception as e:
            return None, str(e)

    def save_to_s3(self, df, job_id, filename):
        """Saves the cleaned dataframe as a CSV to the clean bucket."""
        clean_key = f"cleaned/{job_id}/{filename.replace('.xlsx', '.csv')}"
        
        # Write CSV to a buffer (in-memory)
        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False)
        
        self.s3.put_object(
            Bucket=self.clean_bucket,
            Key=clean_key,
            Body=csv_buffer.getvalue()
        )
        return clean_key