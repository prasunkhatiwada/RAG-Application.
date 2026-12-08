
from app.services.chunking_service import chunk_document

text = """
Python is a popular programming language.

It is widely used in artificial intelligence.

Python is also useful for data science and automation.
"""

fixed_chunks = chunk_document(text, "fixed")

recursive_chunks = chunk_document(text, "recursive")

print("FIXED CHUNKING:")
for chunk in fixed_chunks:
    print(chunk)
    print("---")

print("\nRECURSIVE CHUNKING:")
for chunk in recursive_chunks:
    print(chunk)
    print("---")
