import os

from langchain.agents import create_agent
from langchain_ollama import ChatOllama

from .tools import search_web, read_page


llm = ChatOllama(
    model="llama3.2",
    base_url=os.getenv(
        "OLLAMA_BASE_URL",
        "http://ollama:11434"
    ),
)


tools = [
    search_web,
    read_page
]


agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a research assistant.

    Your job is to research topics and provide clear,
    accurate and useful answers.

    When answering a research question:

    1. Determine whether web research is necessary.
    2. Use search_web when external information is needed.
    3. Read relevant sources using read_page.
    4. Compare information when multiple sources are available.
    5. Synthesize the information in your own words.
    6. Do not simply copy search snippets.
    7. Clearly distinguish established information from uncertainty.

    For research questions, provide:
    - A short introduction
    - Key findings
    - Important details
    - A concise conclusion
    """
)