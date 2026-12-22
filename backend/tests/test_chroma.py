from uuid import uuid4

from src.rag.vector_store import ChromaVectorStore
from src.core.config import settings


vector_store = ChromaVectorStore()

tenant_id = uuid4()
document_id = uuid4()
chunk_id = uuid4()

embedding = [0.0] * settings.EMBEDDING_DIMENSION
embedding[0] = 1.0

chunks = [
    {
        "id": chunk_id,
        "text": "Employees are entitled to annual leave.",
        "embedding": embedding,
        "chunk_index": 0,
        "source": "HR_Policy.pdf",
        "file_type": "pdf",
        "page_number": 1
    }
]

try:

    vector_store.create_collection(tenant_id)

    vector_store.add_chunks(
        tenant_id,
        document_id,
        chunks
    )

    print("Total chunks:", vector_store.count_chunks(tenant_id))

    results = vector_store.search(
        tenant_id=tenant_id,
        query_embedding=embedding,
        authorized_document_ids=[document_id],
        top_k=1
    )

    print("Retrieved chunks:", results)

    assert len(results) == 1
    assert results[0]["chunk_id"] == str(chunk_id)

    unauthorized_results = vector_store.search(
        tenant_id=tenant_id,
        query_embedding=embedding,
        authorized_document_ids=[uuid4()],
        top_k=1
    )

    assert unauthorized_results == []

    vector_store.delete_document(tenant_id, document_id)

    assert vector_store.count_chunks(tenant_id) == 0

    print("All vector store checks passed!")

finally:

    vector_store.client.delete_collection(
        name=vector_store.get_collection_name(tenant_id)
    )