from fastapi import FastAPI
from backend.schemas import ChatRequest, ChatResponse
from backend.rag import generate_answer
app = FastAPI(title="Quervana AI")

@app.get("/")
def home():
    return {"message": "Welcome to Quervana AI"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    answer = generate_answer(request.question)
    return ChatResponse(answer=answer)