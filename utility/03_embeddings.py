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

# print("vectors: ", vector)
# print(f"Vector length/dimensions: {len(vector)}")