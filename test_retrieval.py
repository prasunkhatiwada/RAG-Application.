
from app.services.retrieval_service import (
    retrieve_documents,
    retrieve_context
)

question = "What is the main topic of this document?"

print("\nSearching documents...\n")

results = retrieve_documents(question)

print("RETRIEVED DOCUMENTS:")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Document ID:", result["document_id"])
    print("Similarity Score:", result["score"])
    print("Text:", result["text"][:300])


print("\n\nCOMBINED CONTEXT:")

context = retrieve_context(question)

print(context)
