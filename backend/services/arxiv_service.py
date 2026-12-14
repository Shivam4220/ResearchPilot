
import requests
import xml.etree.ElementTree as ET


ARXIV_API_URL = "https://export.arxiv.org/api/query"

ATOM_NAMESPACE = {
    "atom": "http://www.w3.org/2005/Atom"
}


def search_arxiv_papers(topic: str, max_results: int = 5):

    topic = topic.strip()

    if not topic:
        raise ValueError("Research topic cannot be empty")

    if not 1 <= max_results <= 10:
        raise ValueError("max_results must be between 1 and 10")

    # Remove common words from the research topic
    stop_words = {"and", "or", "the", "of", "in", "for", "to", "a", "an"}

    terms = [
        word.strip()
        for word in topic.split()
        if word.lower() not in stop_words
    ]

    # Build the arXiv search query
    search_query = " AND ".join(
        f"all:{term}" for term in terms
    )

    # Prepare API parameters
    params = {
        "search_query": search_query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending"
    }

    response = requests.get(
        ARXIV_API_URL,
        params=params,
        timeout=30,
        headers={
            "User-Agent": "ResearchPilot/0.1 (research assistant)"
        }
    )

    response.raise_for_status()

    root = ET.fromstring(response.content)

    papers = []

    entries = root.findall("atom:entry", ATOM_NAMESPACE)

    for entry in entries:

        title = entry.findtext(
            "atom:title", default="", namespaces=ATOM_NAMESPACE
        ).strip()

        summary = entry.findtext(
            "atom:summary", default="", namespaces=ATOM_NAMESPACE
        ).strip()

        paper_id = entry.findtext(
            "atom:id", default="", namespaces=ATOM_NAMESPACE
        ).strip()

        published = entry.findtext(
            "atom:published", default="", namespaces=ATOM_NAMESPACE
        ).strip()

        authors = [
            author.findtext(
                "atom:name", default="", namespaces=ATOM_NAMESPACE
            ).strip()
            for author in entry.findall("atom:author", ATOM_NAMESPACE)
        ]

        papers.append({
            "title": title,
            "authors": authors,
            "summary": summary,
            "published": published,
            "paper_url": paper_id,
            "pdf_url": paper_id.replace(
                "http://", "https://"
            ).replace("/abs/", "/pdf/") + ".pdf"
        })

    return papers

