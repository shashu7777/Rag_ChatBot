from llama_index.core.ingestion import IngestionPipeline
from llama_index.core.node_parser import SentenceSplitter
from ingestion_service.app.embedding.embedding_factory import EmbeddingFactory
from ingestion_service.app.vector_store.vector_store_factory import VectorStoreFactory


class DocumentIngestionPipeline:

    def __init__(self):

        self.embedding_model = (
            EmbeddingFactory.create_embedding_model()
        )

        self.vector_store = (
            VectorStoreFactory.create_vector_store()
        )

        self.pipeline = IngestionPipeline(

            transformations=[

                SentenceSplitter(
                    chunk_size=512,
                    chunk_overlap=50
                ),

                self.embedding_model

            ],

            vector_store=self.vector_store

        )

    def process_documents(self, documents):

        nodes = self.pipeline.run(
            documents=documents
        )

        return nodes