import asyncio
import os
from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent

async def test_adk():
    load_dotenv()
    print("--- Testing Google ADK Framework (Streaming) ---")
    
    test_agent = Agent(
        name="TestAgent",
        instruction="You are a test agent. Say 'ADK is working' if you see this.",
        model="gemini-1.5-flash"
    )
    
    try:
        print("Sending message...")
        response_text = ""
        async for chunk in test_agent.run_async("Hello, are you working?"):
            if hasattr(chunk, 'text'):
                response_text += chunk.text
            elif isinstance(chunk, str):
                response_text += chunk
            else:
                # Handle other chunk types if needed
                pass
        print(f"ADK Full Response: {response_text}")
    except Exception as e:
        print(f"ADK Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_adk())
