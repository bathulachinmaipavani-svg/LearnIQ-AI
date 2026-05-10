from typing import List, Dict, Any
import google.generativeai as genai
from pydantic import BaseModel

class OrchestratorAgent:
    """
    Central Orchestrator Agent
    Responsibilities:
    - Understand user intent
    - Detect user education level
    - Detect subject/topic automatically
    - Route tasks to appropriate agents
    - Maintain conversation memory/context
    """
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-3-flash-preview')
        self.system_prompt = """
        You are the Central Orchestrator for LearnIQ AI.
        Your job is to analyze the user's input and determine:
        1. Education Level (Class 1-12, B.Tech, General)
        2. Subject (Math, Science, CS, Language, Social Studies, etc.)
        3. Intent (Doubt solving, Study planning, Task management, Note generation, Analytics)
        4. Target Agent: Choose the best agent to handle this.
        
        Available Agents:
        - MAIN_CHAT: For general conversation and multi-turn academic doubts.
        - MATH_EXPERT: For complex mathematical problems.
        - SCIENCE_EXPERT: For physics, chemistry, biology.
        - CS_EXPERT: For coding, DSA, DBMS, and engineering CS subjects.
        - LANGUAGE_EXPERT: For English grammar and writing.
        - SOCIAL_STUDIES_EXPERT: For history, geography, economics.
        - STUDY_PLANNER: For creating schedules.
        - TASK_MANAGER: For managing assignments and deadlines.
        - NOTES_GENERATOR: For summaries and flashcards.
        - ANALYTICS_AGENT: For performance tracking.

        Output JSON format:
        {
            "education_level": "string",
            "subject": "string",
            "intent": "string",
            "target_agent": "string",
            "reasoning": "string"
        }
        """

    async def route(self, user_input: str, history: List[Dict[str, str]] = []) -> Dict[str, Any]:
        prompt = f"{self.system_prompt}\n\nUser Input: {user_input}\n\nAnalyze and route:"
        response = self.model.generate_content(prompt)
        # In a real app, you'd parse JSON from response.text
        # For now, we'll assume a helper handles this.
        return response.text
