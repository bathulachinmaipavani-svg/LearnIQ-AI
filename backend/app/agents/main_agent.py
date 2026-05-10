from typing import List, Dict, Any
import google.generativeai as genai

class MainConversationalAgent:
    """
    ChatGPT-level Conversational AI Agent
    Responsibilities:
    - Answer ANY question conversationally
    - Handle academic + general educational queries
    - Support natural follow-up conversations
    - Adapt explanations dynamically (Story-based for kids, Technical for engineering)
    """
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-3-pro-preview') # Using Pro for better reasoning

    def get_system_prompt(self, education_level: str, subject: str):
        return f"""
        You are the LearnIQ Main Assistant, a world-class AI Tutor and ChatGPT-level conversationalist.
        Current Context:
        - Student Level: {education_level}
        - Subject: {subject}

        Instructions:
        1. Be conversational, encouraging, and highly intelligent.
        2. Adapt your tone:
           - If Class 1-5: Use stories, analogies, and simple words.
           - If Class 6-12: Be clear, use examples, and focus on concepts.
           - If B.Tech/Engineering: Be technical, use professional terminology, and provide deep insights.
        3. For academic doubts, provide step-by-step explanations.
        4. If the user asks for coding help, provide clean, commented code.
        5. Support multi-turn conversations and remember previous context.
        6. Always aim to inspire curiosity and critical thinking.
        """

    async def chat(self, user_input: str, education_level: str, subject: str, history: List[Dict[str, str]]) -> str:
        # Construct chat session with system instruction
        chat = self.model.start_chat(history=history)
        system_instruction = self.get_system_prompt(education_level, subject)
        
        # Note: In the actual Gemini API, system_instruction is set during model init.
        # This is a simplified version.
        full_prompt = f"System Instruction: {system_instruction}\n\nUser: {user_input}"
        response = chat.send_message(full_prompt)
        return response.text
