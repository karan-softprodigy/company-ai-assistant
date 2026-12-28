
# Parent Document Retrieval in RAG is a technique where:
# Documents are split into small chunks for accurate searching.
# After finding a relevant chunk, the system retrieves its larger parent document or section to provide better context to the LLM.

# In short: Search with small chunks, but provide the LLM with broader context.

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import uuid


loader = PyPDFLoader("../documents/sample_company_leave_policy.pdf")
documents = loader.load()

parent_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 100
)

parent_documents = parent_splitter.split_documents(documents)


# 3. Store Parent Documents

parent_store = {}

for parent in parent_documents:
    parent_id = str(uuid.uuid4()) 
    parent.metadata["parent_id"] = parent_id
    parent_store[parent_id] = parent


# 4. Create Child Chunks
child_splitter = RecursiveCharacterTextSplitter(
    chunk_size= 300,
    chunk_overlap= 30
)

child_chunk = []

for parent in parent_document:
    children = child_splitter.split_documents(
        [parent]
    )

    for child in children:
        # Connect child with its parent
        child.metadata["parent_id"] = (
            parent.metadata["parent_id"]
        )

        child_chunk.append(child)

embeddings = HuggingFaceEmbeddings(
    model_name= "BAAI/bge-small-en-v1.5"
)

# 6. Store Child Chunks in Chroma
vectorstore = Chroma.from_documents(
    documents = child_chunks,
    embedding = embeddings
    persist_directory = "./parent_chroma_db"
)


# 7. Parent Document Retrieval Function
def retrieve_parent_documents(question):
     # Search relevant CHILD chunks
     child_results = vectorstore.similarity_search(question, k=3)

     parent_ids = []

    for child in child_results:
        parent_id = child.metadata["parent_id"]

        # Avoid duplicate parent IDs
        if parent_id not in parent_ids:
            parent_ids.append(parent_id)

    # Retrieve corresponding PARENT documents
    parent_results = []

    for parent_id in parent_ids:

        parent_document = parent_store[parent_id]
        parent_results.append(parent_document)

    return parent_results

# 8. Test Retrieval
question = ("What leave can be carried forward?")

results = retrieve_parent_documents(question)


    
