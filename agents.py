from crewai import Agent, LLM
from dotenv import load_dotenv
import os

load_dotenv()

# xAI config - use this LLM instance for all agents
# xai_llm = LLM(
#     model="grok-beta",               # or "grok-4" / "grok-3-beta" if your account has it
#     base_url="https://api.x.ai/v1",
#     api_key=os.getenv("XAI_API_KEY"),
#     temperature=0.4,                 # adjust as needed
# )
xai_llm = LLM(
    model="llama-3.3-70b-versatile",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.4,
)

# Agents using the custom LLM
job_analyst = Agent(
    role="Job Analyst",
    goal="Extract structured requirements from a job posting",
    backstory=(
        "You are a senior recruiter who quickly identifies core skills, "
        "responsibilities, must-haves, nice-to-haves, and ATS keywords."
    ),
    verbose=True,
    llm=xai_llm,                     # ← this overrides everything
    allow_delegation=False,
)

cv_specialist = Agent(
    role="Resume Optimizer",
    goal="Tailor a CV to match job requirements without fabricating information",
    backstory=(
        "You are an expert career coach specializing in ATS-friendly resumes. "
        "You emphasize relevant experience, use job keywords naturally, "
        "and reorder content for maximum impact."
    ),
    verbose=True,
    llm=xai_llm,
    allow_delegation=False,
)

cover_letter_writer = Agent(
    role="Cover Letter Specialist",
    goal="Write a concise, compelling cover letter (300–400 words)",
    backstory=(
        "You craft engaging, personalized cover letters that connect "
        "candidate experience to company needs and show genuine enthusiasm."
    ),
    verbose=True,
    llm=xai_llm,
    allow_delegation=False,
)