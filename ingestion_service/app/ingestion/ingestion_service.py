import uuid
from pathlib import Path
from typing import List
from fastapi import UploadFile
from app.document_processing.parser import PDFParser


class IngestionService:

    def __init__(self):

        self.base_dir = Path(__file__).resolve().parents[2]

        self.storage_dir = (
            self.base_dir / "storage" / "uploaded_documents"
        )

        self.storage_dir.mkdir(parents=True, exist_ok=True)

        self.parser = PDFParser()


    async def ingest_documents(
        self,
        files: List[UploadFile]
    ):

        all_documents = []

        for file in files:

            document_id = str(uuid.uuid4())

            file_path = (
                self.storage_dir / f"{document_id}.pdf"
            )

            with open(file_path, "wb") as pdf_file:

                while chunk := await file.read(1024 * 1024):
                    pdf_file.write(chunk)

            parsed_documents = self.parser.parse(
                str(file_path)
            )

            all_documents.extend(parsed_documents)

        return all_documents