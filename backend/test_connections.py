from sqlalchemy import text
from src.db.session import engine
from db.chroma import get_chroma_client
from db.redis import get_redis_client


def test_postgres():

    try:

        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT current_database();")
            )

            print("Neon PostgreSQL connected successfully")
            print("Database:", result.scalar())

    except Exception as e:

        print(f"PostgreSQL connection failed: {e}")


def test_chromadb():

    try:

        client = get_chroma_client()

        print("ChromaDB connected successfully")
        print("Heartbeat:", client.heartbeat())

    except Exception as e:

        print(f"ChromaDB connection failed: {e}")


def test_redis():

    try:

        client = get_redis_client()

        print("Redis connection:", client.ping())

    except Exception as e:

        print(f"Redis connection failed: {e}")


if __name__ == "__main__":

    test_postgres()
    test_chromadb()
    test_redis()