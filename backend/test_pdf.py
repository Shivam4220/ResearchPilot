
from backend.services.arxiv_service import search_arxiv_papers
from backend.services.pdf_service import download_and_extract_pdf

papers = search_arxiv_papers(
    "generative AI healthcare",
    max_results=1
)

if papers:
    paper = papers[0]

    print("Downloading:", paper["title"])

    text = download_and_extract_pdf(paper["pdf_url"])

    print("\nExtracted text length:", len(text))

    print("\nFirst 1500 characters:\n")
    print(text[:1500])

else:
    print("No papers found.")
