
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings


BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


class EmbeddingFactory:

    @staticmethod
    def create_embedding_model():

        api_key = os.getenv("GOOGLE_API_KEY")
        model_name = os.getenv("GEMINI_EMBEDDING_MODEL")

        embedding_model = GoogleGenerativeAIEmbeddings(
            model=model_name,
            google_api_key=api_key
        )

        return embedding_model
