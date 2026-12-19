from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

embeddings=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"

)

vectorstore=FAISS.load_local("vectorstore",embeddings,allow_dangerous_deserialization=True)

def retrieve_chunks(query):
    results=vectorstore.similarity_search(query,k=3)
    return results

