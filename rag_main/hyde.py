# Query-transformation technique: HyDE (Hypothetical Document Embeddings).
# Instead of directly embedding the user's question and searching the vector DB, HyDE first asks the LLM to generate a hypothetical answer/document:
# Hypothetical answer means some random answer just using its general knowledge based on LLM's trained data. This answer could be wrong also. Becase LLM is ansering based on its training data not from company's PDF or and document.
# Hypothetical answer of LLM is converted into vectors instead of user's questions and then retriever searches related vectores in DB according to the vectors of Hypothetical answer.

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Create LLM
llm = ChatOllama(
    model= "gemma3:4b"
)

# Create HyDE Prompt
hyde_prompt = ChatPromptTemplate.from_template(
    """
    Write a hypothetical document that would answer the
    following question.

    The document should contain information that could
    potentially answer the question.

    Question:
    {question}

    """
)

# HyDE Generation Chain

hyde_chain = (hyde_prompt | llm | StrOutputParser())

# Embedding Model

embeddings = HuggingFaceEmbeddings(
    model = 'BAAI/bge-small-en-v1.5'
)

# Connect to Chroma

vectorstore = Chroma(
    persist_directory ='./chroma_db',
    embedding_function = embeddings
)


# HyDE Retrieval
def hyde_retrieval(question):

    #step1-Generate hypothetical document
    hypothetical_document = hyde_chain.invoke({
        'question': question
    })

    print("hypothetical_document", hypothetical_document)

    #step2- Search vector DB using hypothetical document
    docs = vectorstore.similarity_search(
        hypothetical_document,
        k=3
    )    

    return docs
