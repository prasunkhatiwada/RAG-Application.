
from app.services.embedding_services import generate_query_embedding
from app.services.vector_service import search_vectors
from app.config import settings


def retrieve_documents(question: str, top_k: int = None):

    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    # Step 1: Convert user question into embedding
    query_embedding = generate_query_embedding(question)

    # Step 2: Search Qdrant for similar vectors
    results = search_vectors(
        query_embedding,
        top_k=top_k or settings.TOP_K
    )

    # Step 3: Return retrieved document chunks
    return results


def retrieve_context(question: str, top_k: int = None):

    results = retrieve_documents(question, top_k)

    if not results:
        return ""

    # Combine retrieved chunks into context
    context = "\n\n".join(
        result["text"] for result in results
    )

    return context
