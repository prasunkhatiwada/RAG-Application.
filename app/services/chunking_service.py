
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from app.config import settings


#Fixed-size chunking
def fixed_size_chunking(text: str):

    chunk_size = settings.CHUNK_SIZE
    overlap = settings.CHUNK_OVERLAP

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


#Recursive character chunking
def recursive_chunking(text: str):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    return splitter.split_text(text)


# Selectable chunking strategy
def chunk_document(text: str, strategy: str):

    if strategy == "fixed":
        return fixed_size_chunking(text)

    elif strategy == "recursive":
        return recursive_chunking(text)

    else:
        raise ValueError("Invalid chunking strategy")
