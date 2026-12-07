
import os
from dotenv import load_dotenv
from crewai import Agent, LLM

load_dotenv()

api_key = os.getenv("API_KEY")

if not api_key:
    raise ValueError("API_KEY is missing from .env")

llm = LLM(
    model="openai/openai/gpt-oss-120b",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("API_KEY"),
    )

researcher = Agent(
    role="AI Researcher",

    goal="Find accurate and useful information about the given research topic.",

    backstory="""
    You are an experienced AI researcher.
    You specialize in finding relevant information,
    identifying important developments, and
    organizing research findings clearly.
    """,

    llm=llm,
    verbose=True,
    allow_delegation=False
)
