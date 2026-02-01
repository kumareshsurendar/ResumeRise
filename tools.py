from crewai.tools import tool
import requests
from bs4 import BeautifulSoup

@tool("Fetch Job Description from URL")
def fetch_job_description(url: str) -> str:
    """
    Retrieve and clean the job description text from a given job posting URL.
    Supports LinkedIn, JobStreet, MyCareersFuture, company career pages, etc.
    Returns the extracted text or an error message if fetching fails.
    """
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")

        # Try several common selectors
        selectors = [
            "div.show-more-less-html__markup",           # LinkedIn main description
            ".job-description",
            "section.job-details",
            "div[data-automation-id='job-description']",
            "div.description__text",
            "main",
            "article",
            "body"
        ]

        text = ""
        for sel in selectors:
            elem = soup.select_one(sel)
            if elem:
                text = elem.get_text(separator="\n", strip=True)
                if len(text) > 200:
                    break

        if not text:
            text = soup.get_text(separator="\n", strip=True)

        lines = [line.strip() for line in text.splitlines() if line.strip()]
        return "\n".join(lines[:1500])  # reasonable limit to avoid token overflow

    except Exception as e:
        return f"Fetch error: {str(e)}. Try pasting the job description manually."
    # """Fetches and extracts the main job description text from a job posting URL."""
    # try:
    #     headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    #     response = requests.get(url, headers=headers, timeout=15)
    #     response.raise_for_status()

    #     soup = BeautifulSoup(response.text, "html.parser")

    #     # Try common selectors (LinkedIn, JobStreet, company pages)
    #     selectors = [
    #         "div.job-description",
    #         "div.description",
    #         ".job-details",
    #         ".description__text",
    #         "div[data-automation-id='job-description']",
    #         "section.job-description",
    #         "article",
    #         "main",
    #     ]

    #     text = ""
    #     for sel in selectors:
    #         elem = soup.select_one(sel)
    #         if elem:
    #             text = elem.get_text(separator="\n", strip=True)
    #             if len(text) > 200:
    #                 break

    #     if not text:
    #         # Fallback: get all readable text
    #         text = soup.get_text(separator="\n", strip=True)

    #     # Clean up
    #     lines = [line.strip() for line in text.splitlines() if line.strip()]
    #     return "\n".join(lines[:1500])  # limit length
    # except Exception as e:
    #     return f"Error fetching job: {str(e)}"