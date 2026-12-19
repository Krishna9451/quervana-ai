from langchain_huggingface import HuggingFaceEmbeddings
from ingestion import chunks
from langchain_community.vectorstores import FAISS
embeddings=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore=FAISS.from_documents(
    chunks,embeddings
)

query="How long does a refund take?"
results=vectorstore.similarity_search(query,k=3)

for result in results:
    print(result.page_content)

vectorstore.save_local("vectorstore")



