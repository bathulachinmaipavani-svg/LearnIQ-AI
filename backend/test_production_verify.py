import httpx
import json
import sys

# Force UTF-8 for Windows console
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def test_learniq_ai():
    url = "http://127.0.0.1:8002/api/chat"
    
    # Testing both Educational explanation and Study Planning
    queries = [
        "I am a Class 10 student. Explain Mitochondria vs Chloroplasts simply.",
        "Now give me a 2-hour study plan for Science to revise this topic."
    ]
    
    user_id = "test_student_001"
    session_id = "live_test_session"
    
    print(f"\n--- STARTING PRODUCTION VERIFICATION TEST ---")
    print(f"Target: {url}\n")

    for i, query in enumerate(queries, 1):
        print(f"[Query {i}]: {query}")
        payload = {
            "user_id": user_id,
            "session_id": session_id,
            "message": query
        }
        
        try:
            response = httpx.post(url, json=payload, timeout=60.0)
            if response.status_code == 200:
                data = response.json()
                response_text = data['response']
                # Clean for console printing
                printable_text = response_text.encode('utf-8', errors='ignore').decode('utf-8')
                print(f"[AI Response]:\n{printable_text}\n")
                print("-" * 50)
            else:
                print(f"[Error {response.status_code}]: {response.text}")
                break
        except Exception as e:
            print(f"[Connection Error]: {e}")
            break

if __name__ == "__main__":
    test_learniq_ai()
