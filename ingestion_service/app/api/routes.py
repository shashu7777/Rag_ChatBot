from typing import List
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from ingestion_service.app.api.dependencies import get_ingestion_service
from ingestion_service.app.ingestion.ingestion_service import IngestionService


router = APIRouter()


@router.post(
    "/upload",
)
async def upload_documents(
    files: List[UploadFile] = File(...),
    ingestion_service: IngestionService = Depends(get_ingestion_service)
):

    if not files:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one PDF document."
        )

    for file in files:

        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail=f"{file.filename} is not a PDF file."
            )

        header = await file.read(5)
        await file.seek(0)

        if header != b"%PDF-":
            raise HTTPException(
                status_code=400,
                detail=f"{file.filename} is not a valid PDF file."
            )

    results = await ingestion_service.ingest_documents(files)
    

    return {"results":results}