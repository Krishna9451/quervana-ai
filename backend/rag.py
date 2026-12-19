from retrieval import retrieve_chunks
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

llm=ChatGroq(model='openai/gpt-oss-120b', temperature=0)

def generate_answer(query):
    chunks=retrieve_chunks(query)
    context = "\n\n".join(chunk.page_content for chunk in chunks)
   
    prompt = f"""
    You are a customer support assistant for quervana.
    Answer the customer's questions using only the provided context.
    If the answer is unavailable , say "I don't have the enough information"

    Context:{context}

    Customer question:
    {query}
    """

    response = llm.invoke(prompt)
    sources = []

    for chunk in chunks:
        source = chunk.metadata["source"]
        page = chunk.metadata["page"] + 1

        reference = f"{source} - Page {page}"

        if reference not in sources:
            sources.append(reference)

    return response.content + "\n\nRetrieved sources:\n" + "\n".join(sources)

print(generate_answer("How long does a refund take ?"))


