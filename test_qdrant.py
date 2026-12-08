from app.services.vector_service import (
    client,
    initialize_collection
)

print("Initializing Qdrant...")

initialize_collection()

print(client.get_collections())