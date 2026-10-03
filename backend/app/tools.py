import requests
from langchain_core.tools import tool
from duckduckgo_search import DDGS
from bs4 import BeautifulSoup

@tool()
def search_web(query:str) -> str:
    """
    search the web for information on a given topic.

    use this tool when current or external information is needed.
    """
    results = []

    with DDGS() as ddgs:
        search_result = ddgs.text(
            query,
            max_results=5
        )
        for result in search_result:
            results.append(
                f"Title: {result.get('title')}\n"
                f"URL: {result.get('href')}\n"
                f"Snippet: {result.get('body')}\n"
            )
    if not results:
        return f"No results found for {query}"
    return "\n---\n".join(results)

@tool()
def read_page(url:str) -> str:
    """
    Read and extract the main text content from a webpage.

    Use this tool when a search result needs to be examined
    in more detail.
    """
    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-agent": "Mozilla/5.0"
            })
        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )
        # Remove elements that usually don't contain
        # useful article content.
        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header"
        ]):
            element.decompose()
        text = soup.get_text(
            separator="\n",
            strip=True,
        )
        # Prevent extremely large pages from being sent
        # to the LLM.
        return text[:12000]
    except Exception as e:
        return f"failed to read the page: {str(e)}"