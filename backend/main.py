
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

    return {
        "message": "Research topic received successfully!",
        "topic": topic,
        "status": "ready_for_research"
    }

