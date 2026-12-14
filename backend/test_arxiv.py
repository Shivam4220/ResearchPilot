from backend.services.arxiv_service import search_arxiv_papers

papers = search_arxiv_papers(
    "generative artificial intelligence healthcare",
    max_results=5
)

print(f"\nFound {len(papers)} papers\n")

for index, paper in enumerate(papers, start=1):
    print(f"\nPaper {index}:")
    print("Title:", paper["title"])
    print("Authors:", paper["authors"])
    print("Published:", paper["published"])
    print("Paper URL:", paper["paper_url"])
    print("PDF URL:", paper["pdf_url"])
    print("Abstract:", paper["summary"][:300])