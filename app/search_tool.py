from tavily import TavilyClient

client = TavilyClient(api_key="YOUR_TAVILY_API_KEY")


def search_web(query):

    response = client.search(query=query, max_results=5)

    urls = []

    for result in response["results"]:
        urls.append(result["url"])

    return urls