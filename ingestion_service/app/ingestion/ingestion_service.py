import os
import uuid
from pathlib import Path
from typing import List
from fastapi import UploadFile
from ingestion_service.app.document_processing.parser import PDFParser
from ingestion_service.app.ingestion.ingestion_pipeline import DocumentIngestionPipeline


class IngestionService:

    def __init__(self):
        
        self.project_root = Path(__file__).resolve().parents[2]

        self.storage_dir = self.project_root / "storage" / "uploaded_documents"

        self.storage_dir.mkdir(parents=True, exist_ok=True)

        self.parser = PDFParser()

        self.ingestion_pipeline = DocumentIngestionPipeline()


    async def ingest_documents(self, files: List[UploadFile]):

        results = []

        all_documents = []

        for file in files:

            document_id = str(uuid.uuid4())

            filename = file.filename

            file_path = self.storage_dir / f"{document_id}.pdf"

            try:

                with open(file_path, "wb") as pdf_file:

                    while chunk := await file.read(1024 * 1024):
                        pdf_file.write(chunk)

                parsed_documents = self.parser.parse(str(file_path))

                for document in parsed_documents:

                    document.metadata.update({
                        "document_id": document_id,
                        "file_name": filename
                    })

                all_documents.extend(parsed_documents)
                
                print("ALL DOCUMENTS: ", all_documents)

                results.append({
                    "document_id": document_id,
                    "filename": filename,
                    "status": "parsed",
                    "parsed_document_count": len(parsed_documents)
                })

            except Exception as e:

                results.append({
                    "document_id": document_id,
                    "filename": filename,
                    "status": "failed",
                    "error": str(e)
                })

        if all_documents:

            nodes = self.ingestion_pipeline.process_documents(
                all_documents
            )

            for result in results:

                if result["status"] == "parsed":

                    result["chunk_count"] = sum(
                        1 for node in nodes
                        if node.metadata.get("document_id") == result["document_id"]
                    )

        else:

            nodes = []

        return {
            "results": results,
            "total_parsed_documents": len(all_documents),
            "total_chunks": len(nodes)
        }