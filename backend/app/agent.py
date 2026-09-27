import os

from langchain.agents import create_agent
from langchain_ollama import ChatOllama

from .tools import search_web


llm = ChatOllama(
    model="llama3.2",
    base_url=os.getenv(
        "OLLAMA_BASE_URL",
        "http://ollama:11434"
    ),
)


tools = [
    search_web
]


agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
You are a research assistant.

Your job is to answer the user's questions accurately.

Use the search_web tool when:
- the user asks about current information
- you need information from the web
- you are unsure about a factual claim
- the user explicitly asks you to research something

When using search results, synthesize the information
rather than simply copying the snippets.

If web research is not necessary, answer directly.
"""
)