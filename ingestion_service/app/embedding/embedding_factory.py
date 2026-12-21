import os
from pathlib import Path
from dotenv import load_dotenv

from llama_index.embeddings.google_genai import GoogleGenAIEmbedding

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


class EmbeddingFactory:

    @staticmethod
    def create_embedding_model():

        api_key = os.getenv("GOOGLE_API_KEY")
        print("API KEY: ", api_key)

        model_name = os.getenv(
            "GEMINI_EMBEDDING_MODEL",
            "gemini-embedding-2"
        )

        embedding_model = GoogleGenAIEmbedding(
            model_name=model_name,
            api_key=api_key
        )

        return embedding_model