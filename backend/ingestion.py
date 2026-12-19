from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader=PyPDFDirectoryLoader("data/")
docs=loader.load()
print (len(docs))

text_spilitter=RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks=text_spilitter.split_documents(docs)
print(len(chunks))