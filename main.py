# main.py
from crewai import Crew, Process
from agents import job_analyst, cv_specialist, cover_letter_writer
from tasks import analyze_job_task, tailor_cv_task, write_cover_task
from jinja2 import Environment, FileSystemLoader
from datetime import datetime
import markdown
import os
from dotenv import load_dotenv

load_dotenv()

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

# Load your original CV text once
try:
    with open("CV.txt", encoding="utf-8") as f:
        cv_content = f.read().strip()
except FileNotFoundError:
    print("Error: CV.txt not found in the current directory.")
    exit(1)

# Create the crew
crew = Crew(
    agents=[job_analyst, cv_specialist, cover_letter_writer],
    tasks=[analyze_job_task, tailor_cv_task, write_cover_task],
    process=Process.sequential,
    verbose=True,
    memory=False,
)

if __name__ == "__main__":
    print("=== Job Tailor Agent with Groq ===\n")
    url = input("Enter full job posting URL: ").strip()

    if not url:
        print("No URL provided. Exiting.")
        exit(1)

    print(f"\nStarting agents for URL: {url}\n")

    # Inject the real URL into the first task's description
    analyze_job_task.description += f"\n\nJob URL to fetch: {url}"

    # Inject user's CV text into the second task
    tailor_cv_task.description = tailor_cv_task.description.format(CV_CONTENT=cv_content)

    # Run the crew
    crew.kickoff()

    # Safe output extraction (str() works in most CrewAI versions)
    job_summary    = str(analyze_job_task.output)
    tailored_cv_md = str(tailor_cv_task.output)
    cover_md       = str(write_cover_task.output)

    # Print everything to console for immediate visibility
    print("\n" + "="*80)
    print("JOB SUMMARY (from Job Analyst):")
    print("-"*80)
    print(job_summary)
    print("\n" + "="*80)

    print("TAILORED CV (from Resume Optimizer):")
    print("-"*80)
    print(tailored_cv_md)
    print("\n" + "="*80)

    print("COVER LETTER (from Cover Letter Specialist):")
    print("-"*80)
    print(cover_md)
    print("="*80)

    # Optional: generate HTML files
    try:
        env = Environment(loader=FileSystemLoader("templates"))

        # Tailored CV HTML
        cv_html_content = markdown.markdown(tailored_cv_md, extensions=["tables", "fenced_code"])
        cv_template = env.get_template("cv_template.html")
        cv_render = cv_template.render(
            name="Kumaresh [Last Name]",
            contact="Sengkang, Singapore | +65 ... | your.email@example.com | linkedin.com/in/yourprofile",
            content=cv_html_content
        )
        with open("output/tailored_cv.html", "w", encoding="utf-8") as f:
            f.write(cv_render)

        # Cover letter HTML
        today = datetime.now().strftime("%d %B %Y")
        cover_html_content = markdown.markdown(cover_md, extensions=["tables", "fenced_code"])
        cover_template = env.get_template("cover_letter_template.html")
        cover_render = cover_template.render(date=today, content=cover_html_content)
        with open("output/cover_letter.html", "w", encoding="utf-8") as f:
            f.write(cover_render)

        print("\nHTML files created in 'output/' folder.")
        print("Open them in browser → Ctrl+P → Save as PDF")
    except Exception as e:
        print(f"\nCould not create HTML files: {e}")
        print("But you can copy the printed text above and use it manually.")

    print("\nDone!")