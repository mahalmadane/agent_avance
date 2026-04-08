from crewai import Agent, Task, Crew,LLM
import os
from dotenv import load_dotenv
load_dotenv()
os.environ["CREWAI_PLATFORM_INTEGRATION_TOKEN"]
os.environ["GROQ_API_KEY"]

llm = LLM(model="groq/llama-3.3-70b-versatile")
# Create an agent with Notion capabilities
team_coordinator = Agent(
    role="Equipe de coordination",
    goal="Coordonner l'activité de l'equipe",
    backstory="Une assistante qui coordonne l'activité de l'equipe",
    apps=['notion'],
    llm=llm
)

# Task to coordinate team activities
coordination_task = Task(
    description="""
    1. Liste les membres de l'equipe
    2. Cite le nombre de page dans notion
    """,
    agent=team_coordinator,
    expected_output="la liste des membres de l'equipe et le nombre de page dans notion"
)

crew = Crew(
    agents=[team_coordinator],
    tasks=[coordination_task]
)

print(crew.kickoff())