import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


class VectorStoreConfig:

    PERSIST_DIR = (
        BASE_DIR / os.getenv(
            "CHROMA_PERSIST_DIR",
            "../shared_storage/chroma"
        )
    ).resolve()

    COLLECTION_NAME = os.getenv(
        "CHROMA_COLLECTION_NAME",
        "documents"
    )