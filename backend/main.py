import os

from fastapi import FastAPI
from langchain_ollama import ChatOllama
from pydantic import BaseModel

from app.tools import search_web
app = FastAPI(
    title="Mini Research Agent",
    version="0.1.0"
)


llm=ChatOllama(
    model="llama3.2",
    base_url=os.getenv("OLLAMA_BASE_URL", "http://ollama:11434"),
)
class SearchRequest(BaseModel):
    query: str
@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "research-agent"
    }
@app.post("/search")
def chat(request: SearchRequest):
    result  = search_web.invoke({
        "query": request.query,
    })
    return {
        "response": result
    }