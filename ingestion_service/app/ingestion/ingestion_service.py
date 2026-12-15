from fastapi import UploadFile
from typing import List


class IngestionService:

    async def ingest_documents(
        self,
        files: List[UploadFile]
    ):
        """
        Receives uploaded documents from the API layer.

        Later, this method will:
        1. Save original PDFs.
        2. Create document records.
        3. Call the PDF parser.
        4. Send parsed documents to the ingestion pipeline.
        """

        results = []

        for file in files:
            results.append({
                "filename": file.filename,
                "status": "received"
            })

        return results