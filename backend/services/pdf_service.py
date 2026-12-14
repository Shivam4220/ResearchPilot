
import requests
from pypdf import PdfReader
from io import BytesIO


def download_and_extract_pdf(pdf_url: str):

    response = requests.get(
        pdf_url,
        timeout=60,
        headers={
            "User-Agent": "ResearchPilot/0.1"
        }
    )

    response.raise_for_status()

    pdf_file = BytesIO(response.content)

    reader = PdfReader(pdf_file)

    extracted_text = ""

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if page_text:
            extracted_text += page_text + "\n"

    return extracted_text
