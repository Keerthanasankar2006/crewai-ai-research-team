
from crewai import Crew, Process

from agent import researcher
from task import research_task, framework_research_task


research_crew = Crew(

    agents=[
        researcher
    ],

    tasks=[
        research_task,
        framework_research_task
    ],

    process=Process.sequential,

    verbose=True

)
