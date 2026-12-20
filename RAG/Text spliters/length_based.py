from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r"C:\Users\KARTIK\Desktop\College\3RD YEAR 5TH SEM\CS 2\CS-II_Question Bank-2025_26.pdf")

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size = 200 ,
    chunk_overlap = 0 ,
    separator = ''
)

result = splitter.split_documents(docs)
print(result)