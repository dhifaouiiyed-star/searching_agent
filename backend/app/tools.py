from langchain_core.tools import tool
from duckduckgo_search import DDGS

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