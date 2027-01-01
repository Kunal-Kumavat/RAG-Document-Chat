"""Loading document"""
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(file_path="./uploads/HDFC-Life-Guaranteed-Income-Insurance-Plan.pdf")

documents = loader.load()


"Splitting into chunks"
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=20
)

chunks = text_splitter.split_documents(documents)

print(f"Total chunks: {len(chunks)}")
print(f"chunk start {chunks} --chunk end")
# for chunk_num, chunk in enumerate(chunks):
#     print(f"Chunk No: {chunk_num + 1}") # Index starts from 0, therefore added 1
#     print(f"Chunk content: {chunk.page_content}") # chunk document consists page_content and metadata