# A Smart Retriever in RAG is an intelligent retrieval system that selects the most relevant information for a user's query using techniques such as semantic search, metadata filtering, query rewriting, and reranking.

# In short: It improves RAG by retrieving better and more relevant context for the LLM.

from query_router import route_question

from hyde import hyde_retrieval

from multi_query import multi_query_retrieval

from retriever import hybrid_retrieval, semantic_retriever

def smart_retrieve(question):

     # 1. Ask Router to choose a strategy
    strategy = route_question(question)
    print("Selected Strategy", strategy)
   
    if strategy == 'semantic':
        docs = semantic_retriever(question)

    elif strategy == 'hybrid':
        docs = hybrid_retrieval(question)

    elif strategy == 'multi_query':
        docs = multi_query_retrieval(question)

    elif strategy == 'hyde':
        docs = hyde_retrieval(question)

    else:
        docs = semantic_retriever(question)

    return docs

    