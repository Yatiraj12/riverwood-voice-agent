"""
Hybrid RAG Retriever

Vector Search (FAISS)
+ BM25 Keyword Search
+ Semantic Reranking
"""

import numpy as np
from rank_bm25 import BM25Okapi
from sklearn.metrics.pairwise import cosine_similarity

from app.rag.embedder import embed_text
from app.rag.vector_store import load_index
from app.services.memory_service import get_conversation


def build_search_query(query, user_id):
    """
    Combine previous question for conversational retrieval
    """

    if not user_id:
        return query

    history = get_conversation(user_id)

    previous_questions = [
        msg["content"]
        for msg in history
        if msg["role"] == "user"
    ]

    if len(previous_questions) > 1:
        previous = previous_questions[-2]
        return previous + " " + query

    return query


def bm25_search(query, documents, top_k=5):
    """
    Keyword-based retrieval
    """

    tokenized_docs = [doc.split() for doc in documents]

    bm25 = BM25Okapi(tokenized_docs)

    tokenized_query = query.split()

    scores = bm25.get_scores(tokenized_query)

    ranked_indices = np.argsort(scores)[::-1][:top_k]

    return [documents[i] for i in ranked_indices]


def vector_search(query_embedding, index, metadata, top_k=5):
    """
    Vector similarity search using FAISS
    """

    query_vector = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_vector, top_k)

    results = []

    for i in indices[0]:
        if i < len(metadata):
            results.append(metadata[i])

    return results


def rerank_chunks(query_embedding, docs):
    """
    Semantic reranking
    """

    doc_embeddings = embed_text(docs)

    scores = cosine_similarity(
        query_embedding,
        np.array(doc_embeddings)
    )[0]

    ranked = sorted(
        zip(docs, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [doc for doc, score in ranked]


def retrieve_documents(query, user_id=None, top_k=5):
    """
    Hybrid retrieval pipeline
    """

    index, metadata = load_index()

    if index is None:
        return ["Knowledge base not initialized."]

    # conversational query
    search_query = build_search_query(query, user_id)

    # embed query
    query_embedding = embed_text([search_query])

    # vector search
    vector_results = vector_search(
        query_embedding,
        index,
        metadata,
        top_k=10
    )

    # BM25 search
    bm25_results = bm25_search(
        search_query,
        metadata,
        top_k=10
    )

    # merge results
    combined_docs = list(set(vector_results + bm25_results))

    # rerank
    ranked_docs = rerank_chunks(
        query_embedding,
        combined_docs
    )

    return ranked_docs[:top_k]