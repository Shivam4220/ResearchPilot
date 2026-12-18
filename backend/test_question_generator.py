from dotenv import load_dotenv

load_dotenv()
from backend.services.arxiv_service import search_arxiv_papers

from backend.services.question_generator import (
    generate_research_questions
)

topic = "Generative AI in Healthcare"

print("Searching research papers...")

papers = search_arxiv_papers(topic, max_results=5)

print(f"Found {len(papers)} papers")

print("\nGenerating research questions using Gemini...")

questions = generate_research_questions(topic, papers)

print("\nGenerated Research Questions:\n")

for index, question in enumerate(questions, start=1):
    print(f"{index}. {question}")
