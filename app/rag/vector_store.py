"""
FAISS vector store operations
"""

import os
import faiss
import pickle
import numpy as np

INDEX_PATH = "data/faiss_index/index.faiss"
META_PATH = "data/faiss_index/index.pkl"


def save_index(index, metadata):
    os.makedirs("data/faiss_index", exist_ok=True)

    faiss.write_index(index, INDEX_PATH)

    with open(META_PATH, "wb") as f:
        pickle.dump(metadata, f)


def load_index():
    if not os.path.exists(INDEX_PATH):
        return None, None

    index = faiss.read_index(INDEX_PATH)

    with open(META_PATH, "rb") as f:
        metadata = pickle.load(f)

    return index, metadata


def create_index(embeddings, documents):
    """
    Create FAISS index
    """

    dimension = len(embeddings[0])

    index = faiss.IndexFlatL2(dimension)

    vectors = np.array(embeddings).astype("float32")

    index.add(vectors)

    metadata = documents

    save_index(index, metadata)

    return index, metadata