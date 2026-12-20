from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r'C:\Users\KARTIK\Desktop\College\3RD YEAR 5TH SEM\CS 2\CS-II_Question Bank-2025_26.pdf')

docs = loader.load()

print(docs[0].page_content)
print(docs[0].metadata)