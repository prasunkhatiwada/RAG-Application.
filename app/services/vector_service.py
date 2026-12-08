
from qdrant_client import QdrantClient, models

from app.config import settings


# Run Qdrant locally
client = QdrantClient(
    path="./qdrant_data"
)


def initialize_collection():

    collections = [
        item.name
        for item in client.get_collections().collections
    ]

    if settings.QDRANT_COLLECTION not in collections:

        client.create_collection(
            collection_name=settings.QDRANT_COLLECTION,
            vectors_config=models.VectorParams(
                size=384,
                distance=models.Distance.COSINE
            )
        )

        print("Qdrant collection created!")

    else:
        print("Qdrant collection already exists!")


def store_vectors(chunks, embeddings, document_id):

    points = []

    for chunk, embedding in zip(chunks, embeddings):

        points.append(
            models.PointStruct(
                id=__import__("uuid").uuid4().hex,
                vector=embedding,
                payload={
                    "text": chunk,
                    "document_id": document_id
                }
            )
        )

    client.upsert(
        collection_name=settings.QDRANT_COLLECTION,
        points=points
    )


def search_vectors(query_embedding, top_k=5):

    results = client.query_points(
        collection_name=settings.QDRANT_COLLECTION,
        query=query_embedding,
        limit=top_k,
        with_payload=True
    )

    return [
        {
            "text": point.payload["text"],
            "document_id": point.payload["document_id"],
            "score": point.score
        }
        for point in results.points
    ]
