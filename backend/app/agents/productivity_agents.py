from typing import List, Dict, Any
import google.generativeai as genai

class ProductivityAgent:
    """
    Handles Study Planning, Task Management, Notes Generation, and Analytics.
    """
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-3-flash-preview')

    async def generate_study_plan(self, syllabus: str, time_available: str) -> str:
        prompt = f"Create a personalized study plan for the following syllabus: {syllabus}. Available time: {time_available}. Optimize for subject balancing and revision."
        response = self.model.generate_content(prompt)
        return response.text

    async def generate_notes(self, content: str) -> Dict[str, Any]:
        prompt = f"""
        Analyze this content and generate:
        1. Chapter Summary
        2. Key Formulas/Concepts
        3. 5 Flashcards (Question/Answer)
        4. Revision Quick Notes
        
        Content: {content}
        
        Output format: Detailed Markdown.
        """
        response = self.model.generate_content(prompt)
        return response.text

    async def analyze_productivity(self, study_logs: List[Dict[str, Any]]) -> str:
        prompt = f"Analyze these study logs and provide insights on weak/strong topics and productivity trends: {study_logs}"
        response = self.model.generate_content(prompt)
        return response.text
