"""
Document ingestion for Riverwood knowledge base
"""

import os

from app.rag.embedder import embed_text
from app.rag.vector_store import create_index


DOCUMENT_PATH = "data/documents/riverwood_knowledge.txt"


def load_documents():
    if not os.path.exists(DOCUMENT_PATH):
        raise FileNotFoundError("Knowledge file not found.")

    with open(DOCUMENT_PATH, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = text.split("\n\n")

    return [chunk.strip() for chunk in chunks if chunk.strip()]


def ingest_documents():
    """
    Build FAISS index from knowledge base
    """

    docs = load_documents()

    print(f"Loaded {len(docs)} document chunks")

    embeddings = embed_text(docs)

    create_index(embeddings, docs)

    print("FAISS index created successfully!")


if __name__ == "__main__":
    ingest_documents()