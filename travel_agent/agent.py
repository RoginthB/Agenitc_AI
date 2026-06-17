from google.adk.agents.llm_agent import Agent
from dotenv import load_dotenv
from google.adk.models.lite_llm import LiteLlm
import os
from travel_agent.tools.travel_tools import search_flights
load_dotenv()

root_agent = Agent(
    model=LiteLlm(model="ollama_chat/gemma4"),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[search_flights]
)
