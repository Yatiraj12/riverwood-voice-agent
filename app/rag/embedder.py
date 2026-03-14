"""
Embedding model loader
"""

from sentence_transformers import SentenceTransformer

_model = None


def get_embedding_model():
    global _model

    if _model is None:
        _model = SentenceTransformer("sentence-transformers/paraphrase-MiniLM-L3-v2")

    return _model


def embed_text(texts):
    """
    Convert text list to embeddings
    """
    model = get_embedding_model()
    return model.encode(texts)