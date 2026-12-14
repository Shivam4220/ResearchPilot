
from fastapi import FastAPI

# Create our ResearchPilot application
app = FastAPI(
    title="ResearchPilot AI",
    description="An Autonomous AI Research Assistant",
    version="1.0"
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

