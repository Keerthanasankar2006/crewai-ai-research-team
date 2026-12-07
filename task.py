
from crewai import Task
from agent import researcher


research_task = Task(

    description="""
    Research the topic Agentic AI.

    Your research should cover:

    1. What is Agentic AI?
    2. How does Agentic AI work?
    3. Important frameworks used in Agentic AI.
    4. Real-world applications.
    5. Challenges and limitations.

    Collect relevant information and provide
    credible sources for important claims.

    Do not invent facts or sources.
    """,

    expected_output="""
    A structured research document containing:

    1. Introduction to Agentic AI.
    2. Five important findings.
    3. Popular Agentic AI frameworks.
    4. Real-world applications.
    5. Challenges and limitations.
    6. Sources with URLs.

    Clearly distinguish verified facts from uncertain claims.
    """,

    agent=researcher

)

framework_research_task=Task(
    description="""
    Research the topic Agentic AI frameworks.

    Your research should cover:

    1. What are the most popular frameworks used in Agentic AI?
    2. How do these frameworks work?
    3. What are the advantages and disadvantages of each framework?
    4. Provide examples of real-world applications for each framework.
    5. Collect relevant information and provide credible sources for important claims.

    Do not invent facts or sources.
    """,

    expected_output="""
    A structured research document containing:

    1. Introduction to Agentic AI frameworks.
    2. Five important findings about popular frameworks.
    3. Advantages and disadvantages of each framework.
    4. Real-world applications for each framework.
    5. Sources with URLs.

    Clearly distinguish verified facts from uncertain claims.
    """,

    agent=researcher

)