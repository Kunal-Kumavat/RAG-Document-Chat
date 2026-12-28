from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(file_path="./uploads/HDFC-Life-Guaranteed-Income-Insurance-Plan.pdf")

documents = loader.load()

print(f"Total Pages: {len(documents)}")
print(documents)