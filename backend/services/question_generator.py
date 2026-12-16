
import os
import json
from google import genai


def generate_research_questions(topic: str, papers: list):
    """
    Generate research questions using Gemini
    based on retrieved research papers.
    """

    # Validate input
    if not topic or not topic.strip():
        raise ValueError("Research topic cannot be empty")

    if not papers:
        raise ValueError("No research papers provided")

    # Check API key
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found")

    # Initialize Gemini client
    client = genai.Client(api_key=api_key)

    # Prepare research paper context
    paper_context = ""

    for index, paper in enumerate(papers[:5], start=1):
        paper_context += f"""
Paper {index}:
Title: {paper.get('title', 'Unknown')}
Authors: {', '.join(paper.get('authors', []))}
Published: {paper.get('published', 'Unknown')}
Abstract: {paper.get('summary', '')[:1500]}

"""

    # Create prompt
    prompt = f"""
You are an academic research assistant.

Research Topic:
{topic}

Retrieved Research Papers:
{paper_context}

Based on the research papers above, generate exactly
6 meaningful research questions.

Requirements:
1. Questions must be relevant to the research topic.
2. Questions must be based on the retrieved papers.
3. Include questions about applications, challenges,
   limitations and future research opportunities.
4. Avoid repetitive questions.
5. Questions should be suitable for academic research.

Return ONLY a valid JSON array of strings.

Example:
[
    "What are the major applications of this technology?",
    "What challenges limit its implementation?"
]
"""

    # Generate response using Gemini
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response")

        # Extract JSON response
        response_text = response.text.strip()

        if response_text.startswith("```"):
            response_text = response_text.replace(
                "```json", ""
            ).replace("```", "").strip()

        questions = json.loads(response_text)

        if not isinstance(questions, list):
            raise ValueError("Gemini did not return a JSON list")

        questions = [
            question.strip()
            for question in questions
            if isinstance(question, str) and question.strip()
        ]

        if len(questions) != 6:
            raise ValueError(
                f"Expected 6 questions, received {len(questions)}"
            )

        return questions

    except Exception as error:
        raise RuntimeError(
            f"Research question generation failed: {error}"
        ) from error


