from crewai import Crew, Agent, Task, Process,LLM
import yaml
from crewai_tools import ScrapeWebsiteTool, SerperDevTool
import os 
from dotenv import load_dotenv
load_dotenv()

os.environ["GROQ_API_KEY"]
os.environ["SERPER_API_KEY"]
os.environ["COHERE_API_KEY"]
# llm1 = LLM(model="groq/meta-llama/llama-4-maverick-17b-128e-instruct")
# llm2= LLM(model="groq/meta-llama/llama-guard-4-12b")
# llm3= LLM(model="groq/openai/gpt-oss-120b")
llm1= LLM(model="ollama/gemma3:1b", base_url="http://localhost:11434")
llm2= LLM(model="ollama/gemma3:1b", base_url="http://localhost:11434")
llm3= LLM(model="ollama/gemma3:1b", base_url="http://localhost:11434")
def search_website(url:str):
    site_web_tool= ScrapeWebsiteTool(website_url=url)
    internet_tool= SerperDevTool()

    with open('config/search/search.yaml', 'r') as file:
        config = yaml.safe_load(file)

    with open('config/search/task.yaml', 'r') as file:
        task_config = yaml.safe_load(file)

    """
    Declaration des agents
    1 - Agent de recherche web
    2 - Agent de recherche internet
    3 - Agent de recherche de rapport
    """
    web_search_agent = Agent(
        config=config['site_web_researcher'],
        llm=llm1,
        
    )

    internet_search_agent = Agent(
        config=config['internet_researcher'],
        llm=llm2,
        
    )

    rapport_search_agent = Agent(
        config=config['rapport_researcher'],
        llm=llm3,
    
    )

    """
    Declaration des taches 
    1 - Agent faire une recherche site web
    2 - Agent fera des recherches sur internet
    3 - Agent de recherche de rapport
    """

    agent_site_web_taks = Task(
        config=task_config['site_web_taks'],
        agent=web_search_agent,
        tools=[site_web_tool],

    )

    agent_internet_task = Task(
        config=task_config['internet_taks'],
        agent=internet_search_agent,
        tools=[internet_tool],

    )

    agent_rapport_task = Task(
        config=task_config['rapport_taks'],
        agent=rapport_search_agent,
        context=[agent_internet_task, agent_site_web_taks],
        markdown=True,
    )

    crew = Crew(
        agents=[web_search_agent, 
                internet_search_agent, 
                rapport_search_agent],
        tasks=[agent_site_web_taks, 
            agent_internet_task, 
            agent_rapport_task],
        verbose=True
    )

    result = crew.kickoff()
    return result.raw