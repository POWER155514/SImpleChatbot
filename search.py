from duckduckgo_search import DDGS


def search_web(query, max_results = 3):
    ddgs = DDGS()
    results = ddgs.text(query)
    return [r["body"] for r in results][:max_results] 

