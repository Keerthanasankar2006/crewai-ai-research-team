# CrewAI – AI Research Team

An AI Research Team built using **CrewAI, Python, and Groq LLM**. This project demonstrates how to create AI agents, assign tasks, organize them into a Crew, and execute workflows using sequential processing.

## Project Overview

The goal of this project is to build an AI-powered research system where specialized agents can collaborate to research a given topic and generate structured research findings.

This project is being developed step by step to understand the fundamentals of CrewAI and multi-agent systems.

## Current Features

- Create AI agents using CrewAI.
- Define agent roles, goals, and backstories.
- Create tasks with descriptions and expected outputs.
- Assign tasks to specific agents.
- Combine agents and tasks using Crew.
- Execute workflows using Sequential Process.
- Start execution using `kickoff()`.
- Integrate Groq LLM with CrewAI.
- Display the final execution result.

## Current Architecture

The current implementation contains one Researcher Agent and one Research Task.

```text
                 main.py
                    |
                    v
                 crew.py
                    |
           +--------+--------+
           |                 |
           v                 v
        agents.py         tasks.py
           |                 |
           v                 v
       Researcher       Research Task
           |                 |
           +--------+--------+
                    |
                    v
             Crew Execution
                    |
                    v
              kickoff()
                    |
                    v
             Research Output
```

## Tech Stack

- Python
- CrewAI
- Groq LLM
- LangChain
- Python Dotenv

## Project Structure

```text
crewai-ai-research-team/
│
├── agents.py
├── tasks.py
├── crew.py
├── main.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/crewai-ai-research-team.git
cd crewai-ai-research-team
```

Install dependencies:

```bash
uv sync
```

Alternatively, install the required packages:

```bash
uv add crewai python-dotenv
uv add langchain-groq
```

## Environment Setup

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/

Never upload your API key to GitHub.

## Run the Project

Execute the main file:

```bash
uv run main.py
```

The Researcher Agent will execute its assigned research task through the Crew.

## CrewAI Concepts Covered

| Concept | Description |
|---|---|
| Agent | Defines an AI worker with a specific role and goal |
| Task | Defines the work assigned to an agent |
| Crew | Combines agents and tasks |
| Process | Controls task execution |
| Sequential Process | Executes tasks in order |
| kickoff() | Starts Crew execution |
| LLM | Powers the AI agent |

## Project Goal

Build a complete multi-agent AI research system and gain practical experience with CrewAI, agent collaboration, task orchestration, tools, and AI workflow automation.

## Author

Keerthana Sankar

Computer Science and Technology Student

Interested in Agentic AI, Generative AI, Python, and Multi-Agent Systems.
