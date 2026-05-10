import httpx
import asyncio

async def test_api_live():
    url = "http://127.0.0.1:8002/api/chat"
    payload = {
        "user_id": "test_user_123",
        "message": "Explain how a Binary Search Tree works and provide a Python implementation."
    }
    
    print(f"--- Sending Live Test Request to {url} ---")
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                print("API Response Status: SUCCESS")
                print(f"AI Response:\n{data['response']}")
            else:
                print(f"API Response Status: FAILED ({response.status_code})")
                print(f"Error: {response.text}")
    except Exception as e:
        print(f"Connection Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_api_live())
