from retriever import hybrid_retrieval
from reranker import rerank_documents


# ============================================================
# 1. Retrieve + Rerank
# ============================================================

def retrieve_and_rerank(question):

    # --------------------------------------------------------
    # Step 1: Hybrid Retrieval
    # --------------------------------------------------------
    candidates = hybrid_retrieval(question)

    # Step 2: Rerank Retrieved Documents
    reranked_documents = rerank_documents(question, candidates)

    return reranked_documents


