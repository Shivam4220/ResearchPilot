from dotenv import load_dotenv

load_dotenv()
from backend.services.arxiv_service import search_arxiv_papers
from backend.services.question_generator import generate_research_questions
from fastapi import FastAPI
from pydantic import BaseModel, Field

# Create ResearchPilot application
app = FastAPI(
    title="ResearchPilot AI",
    description="An Autonomous AI Research Assistant",
    version="1.0"
)


# Define the structure of a research request
class ResearchRequest(BaseModel):
    topic: str = Field(
        min_length=5,
        max_length=300,
        description="The research topic provided by the user"
    )


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to ResearchPilot AI!",
        "status": "Backend is running"
    }


# Health check route
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "ResearchPilot"
    }



# Research topic submission route
@app.post("/research")
def submit_research(request: ResearchRequest):

    topic = request.topic.strip()

    # Step 1: Retrieve research papers from arXiv
    papers = search_arxiv_papers(
        topic=topic,
        max_results=5
    )

    # Step 2: Generate research questions using Gemini
    questions = generate_research_questions(
        topic,
        papers
    )

    # Step 3: Return the research plan
    return {
        "message": "Research plan generated successfully!",
        "topic": topic,
        "total_papers": len(papers),
        "papers": papers,
        "research_questions": questions,
        "total_questions": len(questions),
        "status": "ready_for_research"
    }



@app.get("/papers")
def get_research_papers(topic: str, max_results: int = 5):

    papers = search_arxiv_papers(
        topic=topic,
        max_results=max_results
    )

    return {
        "topic": topic,
        "total_papers": len(papers),
        "papers": papers
    }
