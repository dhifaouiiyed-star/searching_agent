import os

from fastapi import FastAPI
from langchain_ollama import ChatOllama
from pydantic import BaseModel

from app.agent import agent
app = FastAPI(
    title="Mini Research Agent",
    description="A simple agentic research system powered by Ollama and LangChain",
    version="1.0.0"
)


llm=ChatOllama(
    model="llama3.2",
    base_url=os.getenv("OLLAMA_BASE_URL", "http://ollama:11434"),
)
class ResearchRequest(BaseModel):
    topic: str


class ResearchResponse(BaseModel):
    topic: str
    answer: str
@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "research-agent"
    }
@app.post("/search",response_model=ResearchResponse)
def chat(request: ResearchRequest):
    result  = agent.invoke({
        "messages" : [
            {
                "role":"user",
                "content":request.topic
            }
        ]
    })
    messages = result["messages"]
    final_message = messages[-1]
    return ResearchResponse(
        topic=request.topic,
        answer=final_message.content
    )