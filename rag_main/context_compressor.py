from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(
    model= 'gemma3:4b'
)

compression_prompt = ChatPromptTemplate.from_template(
    """
    You are a document context compressor.

    Your task is to extract only the information from the
    document that is relevant to the user's question.

    Rules:
    - Do not answer the question yourself.
    - Do not add any information that is not present in the document.
    - Remove irrelevant information.
    - Keep important details and facts from the document.
    - If the document contains no relevant information, return:
      NO_RELEVANT_INFORMATION

    Question:
    {question}  

    Document:
    {document}

    """
)

compression_chain = ( compression_prompt | llm | StrOutputParser() )

def compress_documents(question, documents):
    compressed_documents = []

    for doc in documents:

        compressed_content = compression_chain.invoke({
        "question": question
        "document": doc.page_content
        })

        #ignore document with no relevant information  
        if (compressed_content.strip() != "NO_RELEVANT_INFORMATION"):
            compressed_documents.append(compressed_content)

    return compressed_documents



