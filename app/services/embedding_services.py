
from sentence_transformers import SentenceTransformer

from app.config import settings


# Load the embedding model
model = SentenceTransformer(
    settings.EMBEDDING_MODEL
)

#convert doc chunk into vector
def generate_embeddings(texts: list[str]):

    embeddings = model.encode(
        texts,
        convert_to_numpy=True
    )

    return embeddings.tolist()

#convert user que into vec
def generate_query_embedding(text: str):

    embedding = model.encode(
        text,
        convert_to_numpy=True
    )

    return embedding.tolist()
