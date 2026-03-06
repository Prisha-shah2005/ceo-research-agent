from app.search_tool import search_web
from app.web_scraper import scrape_page
from app.summarizer import summarize
from app.memory import store_memory, retrieve_memory


def research_ceo(name):

    query = f"{name} CEO biography achievements company"

    links = search_web(query)

    for link in links:

        page = scrape_page(link)

        if page:
            summary = summarize(page)
            store_memory(summary)

    return retrieve_memory()