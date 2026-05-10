import asyncio
import os
from dotenv import load_dotenv
from app.agents.orchestrator import OrchestratorAgent
from app.agents.main_agent import MainConversationalAgent

async def test_system():
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    
    print("--- Starting LearnIQ AI System Test ---")
    
    # 1. Test Orchestrator
    orchestrator = OrchestratorAgent(api_key)
    user_input = "Explain photosynthesis for Class 5"
    print(f"Testing Orchestrator with: '{user_input}'")
    routing_data = await orchestrator.route(user_input)
    print(f"Orchestrator Output: {routing_data}")
    
    # 2. Test Main Agent
    main_agent = MainConversationalAgent(api_key)
    print(f"\nTesting Main Agent (Conversational Mode)...")
    response = await main_agent.chat(user_input, "Class 5", "Science", [])
    print(f"Main Agent Response: {response[:200]}...") # Print first 200 chars
    
    print("\n--- Test Completed Successfully ---")

if __name__ == "__main__":
    asyncio.run(test_system())
