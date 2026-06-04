import os
import arxiv
import wikipedia as wiki_module
from tavily import TavilyClient


def arxiv_search_tool(query: str) -> str:
    """Search academic papers on arXiv and return titles, summaries, and URLs."""
    search = arxiv.Search(query=query, max_results=3)
    results = []
    for paper in search.results():
        results.append(
            f"Title: {paper.title}\n"
            f"Summary: {paper.summary[:500]}\n"
            f"URL: {paper.entry_id}"
        )
    return "\n\n".join(results) if results else "No arXiv results found."


def tavily_search_tool(query: str) -> str:
    """Perform a general web search using the Tavily API."""
    client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
    response = client.search(query=query)
    results = []
    for r in response.get("results", [])[:3]:
        results.append(
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Content: {r.get('content', '')[:500]}"
        )
    return "\n\n".join(results) if results else "No web results found."


def wikipedia_search_tool(query: str) -> str:
    """Retrieve an encyclopedic summary from Wikipedia."""
    try:
        return wiki_module.summary(query, sentences=5)
    except wiki_module.exceptions.DisambiguationError as e:
        return wiki_module.summary(e.options[0], sentences=5)
    except Exception as e:
        return f"Wikipedia error: {e}"
