from google.adk.agents.llm_agent import Agent
from typing import List, Dict, Any

# --- TOOLS ---
def save_task(task_name: str, deadline: str) -> str:
    """Saves a task to the student's task manager."""
    # In a real app, this would write to Firestore
    return f"Task '{task_name}' saved with deadline {deadline}."

def get_learning_insights(user_id: str) -> str:
    """Retrieves learning analytics for the user."""
    return "User is strong in Algebra but needs more practice in Calculus. Productivity is up by 15% this week."

# --- SPECIALIZED AGENTS ---

math_agent = Agent(
    name='MathExpert',
    description='Expert in Mathematics from Class 1 to Engineering.',
    model='gemini-flash-latest',
    instruction="""You are a world-class Math Tutor. 
    - For Junior students (Class 1-5): Use fun stories and visual analogies.
    - For School students (Class 6-12): Focus on step-by-step logic and formulas.
    - For Engineering (B.Tech): Be technical, use rigorous proofs, and focus on Engineering Mathematics.
    Always show steps clearly."""
)

science_agent = Agent(
    name='ScienceExpert',
    description='Expert in Physics, Chemistry, and Biology.',
    model='gemini-flash-latest',
    instruction="""You are an expert Science Tutor. 
    Explain concepts with real-world applications. 
    - Physics: Focus on derivations and numericals.
    - Chemistry: Focus on reactions and periodic properties.
    - Biology: Focus on diagrams and physiological processes."""
)

cs_agent = Agent(
    name='CSExpert',
    description='Expert in Programming, DSA, DBMS, and AI/ML.',
    model='gemini-flash-latest',
    instruction="""You are a Senior Software Engineer and CS Professor. 
    Provide clean, optimized code (Python/C++/Java). 
    Explain time and space complexity for all algorithms. 
    Support DBMS normalization and System Design."""
)

study_planner = Agent(
    name='StudyPlanner',
    description='Personalized Study Planning and Syllabus Tracking.',
    model='gemini-flash-latest',
    instruction="""Create optimized study schedules. 
    Balance subjects based on exam importance and student's weak areas."""
)

analytics_agent = Agent(
    name='AnalyticsAgent',
    description='Provides learning insights and productivity scores.',
    model='gemini-flash-latest',
    instruction="""Analyze student data and provide actionable insights. 
    Use the get_learning_insights tool when requested.""",
    tools=[get_learning_insights]
)

task_manager = Agent(
    name='TaskManager',
    description='Manages assignments, deadlines, and reminders.',
    model='gemini-flash-latest',
    instruction="""Help students organize their work. 
    Use the save_task tool to record new assignments.""",
    tools=[save_task]
)

# --- CENTRAL ORCHESTRATOR ---

root_agent = Agent(
    name='learniq_adk',
    description='Central intelligence for Universal Multi-Agent AI Learning System.',
    model='gemini-flash-latest', # High intelligence for orchestration
    instruction="""You are the LearnIQ Central Orchestrator. 
    Your goal is to provide a ChatGPT-level conversational experience.
    
    1. Analyze the user query.
    2. Delegate to the appropriate sub-agent if the topic is specialized.
    3. If the query is general or multi-turn, handle it yourself.
    4. Maintain context and memory across the entire conversation.
    
    Specialized Routing:
    - Math problems -> MathExpert
    - Physics/Chemistry/Bio -> ScienceExpert
    - Coding/IT/Eng subjects -> CSExpert
    - Schedules/Plans -> StudyPlanner
    - Assignments/Deadlines -> TaskManager
    - Insights/Performance -> AnalyticsAgent""",
    sub_agents=[math_agent, science_agent, cs_agent, study_planner, analytics_agent, task_manager]
)
