from crewai import Task
from tools import fetch_job_description
from agents import job_analyst, cv_specialist, cover_letter_writer
cv_tailor = cv_specialist  # alias for clarity
analyze_job_task = Task(
    description=(
        "Fetch the job posting from the provided URL and create a structured summary:\n"
        "- Job title and company\n"
        "- Key responsibilities (bullet list)\n"
        "- Required skills & qualifications (must-have / nice-to-have)\n"
        "- Keywords for ATS\n"
        "Be concise but complete."
    ),
    expected_output="Markdown formatted job analysis with sections",
    agent=job_analyst,
    tools=[fetch_job_description],
)

tailor_cv_task = Task(
    description=(
        "Using the job analysis and the user's CV content:\n"
        "1. Read CV.txt\n"
        "2. Reorder sections, emphasize matching experience/skills\n"
        "3. Add/rephrase bullet points with job keywords naturally\n"
        "4. Keep total length similar to original\n"
        "Output the full tailored CV in clean markdown/plain text."
    ),
    expected_output="Full tailored CV text (markdown or plain)",
    agent=cv_tailor,
    context=[analyze_job_task],
)

write_cover_task = Task(
    description=(
        "Write a professional cover letter using:\n"
        "- The job analysis\n"
        "- The tailored CV\n"
        "- User's original CV for personal tone\n"
        "Structure: Greeting, intro paragraph, 2 body paragraphs, closing.\n"
        "Keep under 400 words. Use [Your Name] and [Company Name] placeholders."
    ),
    expected_output="Complete cover letter text",
    agent=cover_letter_writer,
    context=[analyze_job_task, tailor_cv_task],
)