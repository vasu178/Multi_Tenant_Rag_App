import chromadb
from functools import lru_cache
from core.config import settings


@lru_cache(maxsize=1)
def get_chroma_client():

    client = chromadb.HttpClient(
        host=settings.CHROMA_HOST,
        port=settings.CHROMA_PORT
    )

    return client