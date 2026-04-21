from fastapi import APIRouter, UploadFile, File, HTTPException, status, Depends
from typing import List, Annotated
from src.services.upload_service import UploadService
from src.dto.upload_response import UploadResponse
from src.dto.upload_error_response import UploadErrorResponse
import traceback

router = APIRouter()

# Dependency to provide the business logic service
def get_upload_service() -> UploadService:
    return UploadService()

@router.post(
    "/upload",
    status_code=status.HTTP_201_CREATED,
    summary="Upload Input Files",
    description="Accepts multiple files (excel, pdf, etc.), validates presence, and streams them to S3.",
    response_model=UploadResponse,
    responses={
        400: {"model": UploadErrorResponse, "description": "Validation Error (e.g., missing mandatory files)"},
        500: {"description": "Internal Server Error during file streaming or state update"}
    }
)
async def upload_files(
    files: Annotated[List[UploadFile], File(description="Upload Files and  Documents")] ,
    service: UploadService = Depends(get_upload_service)
):
    """
    Endpoint to handle multi-part file uploads for GE Aerospace MRO billing.
    - Performs Level 1 Validation (file presence).
    - Streams heavy data to S3.
    - Initiates asynchronous background processing.
    """
    try:
        # service handles the core logic, S3 upload, and returns metadata
        result = await service.handle_upload(files)

        return UploadResponse(
            status="success",
            message="Files uploaded successfully. Processing and reconciliation started.",
            job_id=result["job_id"],
            files=result["files"]
        )

    except ValueError as ve:
        # This handles your 'Level 1' check: missing or incorrect files
        # We assume the service raises a ValueError with a clear message
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "status": "error",
                "message": str(ve),
                "missing_files": getattr(ve, "missing_files", None)
            }
        )

    except Exception as e:
        # Log the full error internally for debugging
        # But return a clean, professional message to the biller
        print(traceback.format_exc()) 
        # raise HTTPException(status_code=500, detail=str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "status": "error",
                "message": "An unexpected error occurred during the upload process."
            }
        )