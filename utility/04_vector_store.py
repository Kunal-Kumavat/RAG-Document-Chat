"""Loading document"""
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(file_path="./uploads/HDFC-Life-Guaranteed-Income-Insurance-Plan.pdf")

documents = loader.load() # convert pdf into 1 Document objects per page containing page_content and metadata 


"Splitting into chunks"
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=20
)

chunks = text_splitter.split_documents(documents) # list of chunks

# print(f"Total chunks: {len(chunks)}")
# print(f"chunk start {chunks} --chunk end")


"""Implementation of vector embeddings using Ollama"""

from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(model="nomic-embed-text")

vector = embeddings.embed_documents([chunk.page_content for chunk in chunks]) # Vector embeddings list - list of numerical values


"""Create and store vector embeddings in FAISS vector database"""
from langchain_community.vectorstores import FAISS

vector_store = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)


print(f"vector_store.index.d {vector_store.index.d}") # FAISS index object
print(f"Number of vectors in the FAISS index: {vector_store.index.ntotal}")

# first_vector = vector_store.index.reconstruct(0) # reconstruct the first vector in the FAISS index
# print(f"First vector in the FAISS index: {first_vector}")    
# print(f"First 5 elements of the first vector: {first_vector[:5]}") # Vector length/dimensions


vector_store.save_local("./vector_store/") # Save the FAISS vector store locally.