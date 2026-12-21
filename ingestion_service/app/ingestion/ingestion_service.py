import os
import uuid
from pathlib import Path
from typing import List
from fastapi import UploadFile
from ingestion_service.app.document_processing.parser import PDFParser
from ingestion_service.app.ingestion.ingestion_pipeline import DocumentIngestionPipeline


BASE_DIR = Path(__file__).resolve().parents[2]


class IngestionService:

    def __init__(self):

        self.storage_dir = BASE_DIR / "storage" / "uploaded_documents"
        self.storage_dir.mkdir(parents=True, exist_ok=True)

        self.parser = PDFParser()
        self.ingestion_pipeline = DocumentIngestionPipeline()

    async def ingest_documents(self, files: List[UploadFile]):

        all_documents = []
        upload_results = []

        for file in files:

            filename = Path(file.filename or "uploaded.pdf").name

            upload_id = str(uuid.uuid4())

            file_path = self.storage_dir / f"{upload_id}.pdf"

            with open(file_path, "wb") as pdf_file:

                while True:
                    chunk = await file.read(1024 * 1024)

                    if not chunk:
                        break

                    pdf_file.write(chunk)

            parsed_documents = self.parser.parse(str(file_path))
            
            stable_document_id = str(
                uuid.uuid5(
                    uuid.NAMESPACE_URL,
                    f"pdf:{filename.casefold()}"
                )
            )
            
            print("DOCUMENT ID: ", stable_document_id)

            for index, document in enumerate(parsed_documents):

                document.id_ = f"{stable_document_id}_{index}"

                volatile_metadata = [
                    "file_path",
                    "file_directory",
                    "file_size",
                    "creation_date",
                    "last_modified_date",
                    "last_accessed_date"
                ]

                for key in volatile_metadata:
                    document.metadata.pop(key, None)

                document.metadata.update({
                    "document_id": stable_document_id,
                    "file_name": filename
                })

                all_documents.append(document)

            upload_results.append({
                "upload_id": upload_id,
                "document_id": stable_document_id,
                "filename": filename,
                "parsed_documents": len(parsed_documents)
            })

        if all_documents:

            nodes = self.ingestion_pipeline.process_documents(
                all_documents
            )

        else:
            nodes = []

        return {
            "status": "success",
            "documents": upload_results,
            "new_chunks_processed": len(nodes)
        }