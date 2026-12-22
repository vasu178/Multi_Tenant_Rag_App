from uuid import UUID
from db.chroma import get_chroma_client
from core.config import settings

class ChromaVectorStore:
    def __init__(self):
        self.client=get_chroma_client()
        self.embedding_model=settings.EMBEDDING_MODEL
        self.embedding_dimension=settings.EMBEDDING_DIMENSION

    def get_collection_name(self,tenant_id):
        tenant_id=UUID(str(tenant_id))
        return f"tenant_{tenant_id}_v1"

    def create_collection(self,tenant_id):
        collection=self.client.get_or_create_collection(
            name=self.get_collection_name(tenant_id),
            embedding_function=None,
            configuration={
                "hnsw": {
                    "space": "cosine"
                }
            }
        )
        return collection

    #retrieve collection
    def get_collection(self,tenant_id):
        return self.client.get_collection(
            name=self.get_collection_name(tenant_id),
            embedding_function=None
        )

    #add_chunks
    def add_chunks(self,tenant_id,document_id,chunks):
        if not chunks:
            return


        collection=self.create_collection(tenant_id)
        ids=[]
        documents=[]
        embeddings=[]
        metadatas=[]

        for chunk in chunks:

            embedding = [float(value) for value in chunk["embedding"]]

            if len(embedding) != self.embedding_dimension:
                raise ValueError("Incorrect embedding dimension")

            metadata = {
            "tenant_id": str(tenant_id),
            "document_id": str(document_id),
            "chunk_index": chunk["chunk_index"],
            "source": chunk["source"],
            "file_type": chunk["file_type"],
            "embedding_model": self.embedding_model
        }

            if chunk.get("page_number") is not None:
                metadata["page_number"] = chunk["page_number"]

            ids.append(str(chunk["id"]))
            documents.append(chunk["text"])
            embeddings.append(embedding)
            metadatas.append(metadata)

        collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )
    #query answer retrieveal
    def search(self, tenant_id, query_embedding, authorized_document_ids, top_k=5):

        if not authorized_document_ids:
            return []

        if len(query_embedding) != self.embedding_dimension:
            raise ValueError("Incorrect query embedding dimension")

        if top_k < 1:
            raise ValueError("top_k must be positive")

        collection = self.get_collection(tenant_id)

        results = collection.query(
            query_embeddings=[
                [float(value) for value in query_embedding]
            ],
            n_results=top_k,
            where={
                "$and": [
                    {
                        "tenant_id": {
                            "$eq": str(tenant_id)
                        }
                    },
                    {
                        "document_id": {
                            "$in": [
                                str(doc_id)
                                for doc_id in authorized_document_ids
                            ]
                        }
                    }
                ]
            },
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        retrieved_chunks = []

        for i, chunk_id in enumerate(results["ids"][0]):
            retrieved_chunks.append({
                "chunk_id": chunk_id,
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "distance": results["distances"][0][i]
            })

        return retrieved_chunks

    #delete documents for tenant
    def delete_document(self, tenant_id, document_id):

        collection = self.get_collection(tenant_id)

        collection.delete(
            where={
            "$and": [
                {"tenant_id": {"$eq": str(tenant_id)}},
                {"document_id": {"$eq": str(document_id)}}
            ]
        }
    )
    #count stored chunks
    def count_chunks(self, tenant_id):

        collection = self.get_collection(tenant_id)

        return collection.count()   