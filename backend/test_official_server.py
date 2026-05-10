import httpx
import asyncio
import json

async def test_official_adk_server():
    url = "http://127.0.0.1:8001/run"
    payload = {
        "appName": "learniq_adk",
        "userId": "user_123",
        "sessionId": "session_456",
        "newMessage": {
            "role": "user",
            "parts": [{"text": "Solve x^2 - 5x + 6 = 0 step by step."}]
        }
    }
    
    print(f"--- Sending Request to Official ADK Server: {url} ---")
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(url, json=payload)
            if response.status_code == 200:
                events = response.json()
                print("API Response Status: SUCCESS")
                # Official ADK returns a list of events
                for event in events:
                    if event.get('content') and event['content'].get('parts'):
                        for part in event['content']['parts']:
                            if 'text' in part:
                                print(f"AI: {part['text']}")
            else:
                print(f"API Response Status: FAILED ({response.status_code})")
                print(f"Error: {response.text}")
    except Exception as e:
        print(f"Connection Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_official_adk_server())
