from pathlib import Path
from llama_index.core.ingestion import (
    IngestionPipeline,
    DocstoreStrategy,
)
from llama_index.core.ingestion.cache import DEFAULT_CACHE_NAME
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.storage.docstore import SimpleDocumentStore
from llama_index.core.storage.storage_context import DOCSTORE_FNAME

from ingestion_service.app.embedding.embedding_factory import EmbeddingFactory
from ingestion_service.app.vector_store.vector_store_factory import VectorStoreFactory


BASE_DIR = Path(__file__).resolve().parents[2]


class DocumentIngestionPipeline:

    def __init__(self):

        self.embedding_model = EmbeddingFactory.create_embedding_model()

        self.vector_store = VectorStoreFactory.create_vector_store()

        self.docstore_dir = BASE_DIR / "storage" / "docstore"
        self.docstore_dir.mkdir(parents=True, exist_ok=True)

        self.pipeline = IngestionPipeline(
            transformations=[
                SentenceSplitter(
                    chunk_size=512,
                    chunk_overlap=50
                ),
                self.embedding_model
            ],
            vector_store=self.vector_store,
            docstore=SimpleDocumentStore(),
            docstore_strategy=DocstoreStrategy.UPSERTS
        )

        docstore_file = self.docstore_dir / DOCSTORE_FNAME
        cache_file = self.docstore_dir / DEFAULT_CACHE_NAME

        if docstore_file.exists() and cache_file.exists():
            self.pipeline.load(
                persist_dir=str(self.docstore_dir)
            )

    def process_documents(self, documents):

        nodes = self.pipeline.run(
            documents=documents
        )
        
        print(len(nodes))

        self.pipeline.persist(
            persist_dir=str(self.docstore_dir)
        )

        return nodes
