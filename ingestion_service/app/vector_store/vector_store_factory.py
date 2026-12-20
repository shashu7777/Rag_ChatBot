import chromadb

from llama_index.vector_stores.chroma import ChromaVectorStore

from ingestion_service.app.vector_store.vector_store_config import VectorStoreConfig


class VectorStoreFactory:

    @staticmethod
    def create_vector_store():

        chroma_client = chromadb.PersistentClient(
            path=str(VectorStoreConfig.PERSIST_DIR)
        )

        chroma_collection = chroma_client.get_or_create_collection(
            name=VectorStoreConfig.COLLECTION_NAME
        )

        vector_store = ChromaVectorStore(
            chroma_collection=chroma_collection
        )

        return vector_store