# A Query Router is a component in RAG that analyzes a user's query and routes it to the most appropriate data source, retriever, or processing pipeline.

# Example: A question about company policies goes to the policy database, while a technical question goes to the technical documentation.

# In short: Right query → Right source.


from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(
    model = "gemma3:4b"
)

# 2. Router Prompt

routerPrompt = ChatPromptTemplate.from_template(
    """
   You are a query router for a RAG system.

   Your job is to select exactly ONE retrieval strategy.
   Choose according to these strict rules:

   1. semantic
   Use ONLY for a simple, direct question asking about
   one topic.

   2. hybrid
   Use ONLY when the question contains an exact identifier,
   error code, product name, ID, number, or technical term
   that must be matched precisely.

   3. multi_query
   Use when the question asks about multiple different topics
   or requires information from multiple perspectives.

   4. hyde
   Use when the question is vague, indirect, or uses different
   words than the terminology likely used in the documents.

   IMPORTANT:
   Do not choose hybrid unless an exact identifier, code,
   ID, or specific technical term needs exact matching.

   Return ONLY one of these four words:
   semantic
   hybrid
   multi_query
   hyde

   Question:
   {question}

    """
)

router_chain = (routerPrompt | llm | StrOutputParser())

#  Route Question

def route_question(question):

    strategy = router_chain.invoke({
        "question": question
    })

    return strategy.strip().lower()

