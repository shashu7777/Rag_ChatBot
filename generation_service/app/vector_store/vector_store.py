import os
from pathlib import Path
import chromadb
from dotenv import load_dotenv
from langchain_chroma import Chroma
from app.embeddings.embedding_factory import EmbeddingFactory


BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


class VectorStore:

    def __init__(self):

        self.persist_directory = str(
            (BASE_DIR / os.getenv(
                "CHROMA_PERSIST_DIR",
                "../shared_storage/chroma"
            )).resolve()
        )

        self.collection_name = os.getenv(
            "CHROMA_COLLECTION_NAME",
            "documents"
        )

        self.chroma_client = chromadb.PersistentClient(
            path=self.persist_directory
        )

        self.chroma_client.get_collection(
            name=self.collection_name
        )

        self.embedding_model = (
            EmbeddingFactory.create_embedding_model()
        )

        self.vector_store = Chroma(
            client=self.chroma_client,
            collection_name=self.collection_name,
            embedding_function=self.embedding_model,
            create_collection_if_not_exists=False
        )

    def get_vector_store(self):

        return self.vector_store
