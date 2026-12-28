from langchain_classic.retrievers import ParentDocumentRetriever
from langchain_core.stores import InMemoryStore

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


loader = PyPDFLoader("../documents/sample_company_leave_policy.pdf")
documents =  loader.load()

parent_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100
)

child_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=30
)

embeddings = HuggingFaceEmbeddings(
    model_name= 'BAAI/bge-small-en-v1.5'
)

vectorstore = Chroma(
    collection_name= "parent_documents",
    embedding_function= embeddings,
    persist_directory= "./parent_chroma_db"
)

# 6. Create Parent Document Store
# For learning purposes, this is perfectly fine. In a production application, you would typically use a persistent document store for the parent documents.
parent_store = InMemoryStore()  #This means the parent documents exist only in RAM. When the Python program stops: Parent InMemoryStore → Lost 

retriever = ParentDocumentRetriever(
    vectorstore = vectorstore, #This stores: Small Child Chunks + Their Embeddings
    docstore= parent_store, #This stores: Large Parent Documents
    parent_splitter=parent_splitter,
    child_splitter=child_splitter
)

retriever.add_documents(
    documents
)

question= "What leave can be carried forward?"
results = retriever.invoke(question)

print('results=----')

for index, result in enumerate(results, start=1):
    print("\n {index}")
    print(result.page_content)