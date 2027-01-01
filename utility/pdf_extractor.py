from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(file_path="./uploads/HDFC-Life-Guaranteed-Income-Insurance-Plan.pdf")

documents = loader.load()

print(f"Total Pages: {len(documents)}")
print(documents)

"""
print(documents) will output a list of Document objects, each containing the page_content from the PDF along with its metadata. For example:
[
    Document(
        page_content="Product Name: Industrial Cooling Unit X200...",
        metadata={
            "source": "product.pdf",
            "page": 0
        }
    ),

    Document(
        page_content="Installation Instructions: ...",
        metadata={
            "source": "product.pdf",
            "page": 1
        }
    )
]
"""