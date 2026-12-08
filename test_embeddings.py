from app.services.embedding_services import (
    generate_embeddings,
    generate_query_embedding
)

texts = [
    "Python is a programming language.",
    "Machine learning is a branch of AI."
]

vectors = generate_embeddings(texts)

print("Number of vectors:", len(vectors))
print("Vector dimensions:", len(vectors[0]))

query_vector = generate_query_embedding(
    "What is Python?"
)

print("Query vector dimensions:", len(query_vector))