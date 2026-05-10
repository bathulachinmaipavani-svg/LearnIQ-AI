from google.adk.agents.llm_agent import Agent
from google.adk.agents.types import AgentConfig
from typing import List, Dict, Any
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

# 1. Subject Experts
math_agent = Agent(
    name="MathExpert",
    instruction="""You are a Mathematics Expert. Solve problems step-by-step. 
    Support Class 1 to B.Tech. For kids, use stories. For engineering, be technical.""",
    model="gemini-1.5-flash"
)

science_agent = Agent(
    name="ScienceExpert",
    instruction="""You are a Science Expert (Physics, Chemistry, Biology). 
    Explain concepts with real-world examples and scientific accuracy.""",
    model="gemini-1.5-flash"
)

cs_agent = Agent(
    name="CSExpert",
    instruction="""You are a Computer Science Expert. Handle coding, DSA, DBMS, and AI/ML. 
    Provide optimized code and technical explanations.""",
    model="gemini-1.5-flash"
)

# 2. Operational Agents
study_planner = Agent(
    name="StudyPlanner",
    instruction="""Generate personalized study plans and schedules. 
    Optimize for subject balancing and revision.""",
    model="gemini-1.5-flash"
)

# 3. Main Orchestrator
# In ADK, we can use a root agent with delegates
orchestrator = Agent(
    name="LearnIQ_Orchestrator",
    instruction="""You are the Central Orchestrator for LearnIQ AI.
    Your job is to route user queries to the best expert.
    - If math related -> MathExpert
    - If science related -> ScienceExpert
    - If coding/CS related -> CSExpert
    - If planning related -> StudyPlanner
    - Otherwise, answer yourself as a ChatGPT-level assistant.""",
    model="gemini-1.5-pro",
    delegates=[math_agent, science_agent, cs_agent, study_planner]
)

async def get_ai_response(user_input: str, history: List[Dict[str, str]] = []):
    # ADK Agents handle history and state
    response = await orchestrator.run(user_input)
    return response.text
