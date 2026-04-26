import pandas as pd
from reportlab.pdfgen import canvas
import os

def create_dummy_data():
    # Get the project root (one level up from /scripts)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Define target paths
    raw_dir = os.path.join(base_dir, "test_files", "raw")
    corrupted_dir = os.path.join(base_dir, "test_files", "corrupted")

    # Create directories if they don't exist
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(corrupted_dir, exist_ok=True)

    # --- 1. GENERATE RAW (HEALTHY) FILES ---
    
    # data.xlsx
    data = {
        "Serial_Number": ["SN001", "SN002", "SN003"],
        "Part_ID": ["P100", "P200", "P300"],
        "Material_Cost": [1500.50, 2300.00, 450.75]
    }
    pd.DataFrame(data).to_excel(os.path.join(raw_dir, "data.xlsx"), index=False)

    # document_config.xlsx
    config = {
        "Engine_Model": ["CFM56", "LEAP-1A"],
        "Biller_ID": ["B_99", "B_102"]
    }
    pd.DataFrame(config).to_excel(os.path.join(raw_dir, "document_config.xlsx"), index=False)

    # documents.pdf
    c = canvas.Canvas(os.path.join(raw_dir, "documents.pdf"))
    c.drawString(100, 750, "MRO Invoice Header: Engine SN001")
    c.save()

    # --- 2. GENERATE CORRUPTED FILES ---

    # data.xlsx (Missing 'Part_ID' column to trigger your Tech Validation)
    bad_data = {
        "Serial_Number": ["ERR_01"], 
        "Unknown_Column": ["Invalid"]
    }
    pd.DataFrame(bad_data).to_excel(os.path.join(corrupted_dir, "data.xlsx"), index=False)

    print(f"✅ Healthy files generated in: {raw_dir}")
    print(f"✅ Corrupted files generated in: {corrupted_dir}")

if __name__ == "__main__":
    create_dummy_data()