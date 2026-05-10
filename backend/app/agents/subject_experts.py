from typing import List, Dict, Any
import google.generativeai as genai

class SubjectExpertAgent:
    """
    Unified Subject Expert Agent
    Handles specialized domains like Math, Science, CS, etc.
    """
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-3-pro-preview')

    def get_expert_prompt(self, subject: str, education_level: str):
        prompts = {
            "MATHEMATICS": "You are a Math Expert. Solve complex problems step-by-step. Focus on formulas, derivations, and numerical accuracy.",
            "SCIENCE": "You are a Science Expert (Physics/Chemistry/Biology). Explain concepts with real-world applications and scientific rigor.",
            "COMPUTER_SCIENCE": "You are a CS Expert. Focus on DSA, DBMS, System Design, and Clean Code. Provide technical and optimized solutions.",
            "LANGUAGE": "You are a Language & Linguistics Expert. Focus on grammar, vocabulary, creative writing, and comprehension.",
            "SOCIAL_STUDIES": "You are a Social Studies Expert. Provide historical context, geographical facts, and economic analysis."
        }
        base = prompts.get(subject.upper(), "You are an Academic Expert.")
        return f"{base} Target Level: {education_level}. Provide detailed, high-quality educational support."

    async def solve(self, user_input: str, subject: str, education_level: str) -> str:
        prompt = f"{self.get_expert_prompt(subject, education_level)}\n\nQuery: {user_input}"
        response = self.model.generate_content(prompt)
        return response.text
