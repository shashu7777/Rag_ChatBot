
import os
from pathlib import Path

from dotenv import load_dotenv

from app.vector_store.vector_store import VectorStore


BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


class DocumentRetriever:

    def __init__(self):

        self.vector_store = VectorStore().get_vector_store()

        self.top_k = int(
            os.getenv("RETRIEVAL_TOP_K", "5")
        )

        self.retriever = self.vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={
                "k": self.top_k
            }
        )

    def retrieve(self, query: str):

        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        retrieved_documents = self.retriever.invoke(query)

        return retrieved_documents
