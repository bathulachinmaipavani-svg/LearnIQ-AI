import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# ADK & GenAI Imports
from google.adk.apps.app import App
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.artifacts import InMemoryArtifactService
from google.adk.auth.credential_service.in_memory_credential_service import InMemoryCredentialService
from google.genai import types

# Import our agent
from learniq_adk.agent import root_agent

# Load environment variables
load_dotenv(dotenv_path="learniq_adk/.env")

app = FastAPI(title="LearnIQ AI Backend")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize ADK Runner
# Note: Using InMemory services for simple multi-agent demo
session_service = InMemorySessionService()
artifact_service = InMemoryArtifactService()
credential_service = InMemoryCredentialService()

agentic_app = App(
    name="learniq_ai",
    root_agent=root_agent
)

runner = Runner(
    app=agentic_app,
    session_service=session_service,
    artifact_service=artifact_service,
    credential_service=credential_service,
    auto_create_session=True
)

class ChatRequest(BaseModel):
    message: str
    user_id: str = "default_user"
    session_id: str = "default_session"

@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        # Create the message content using official GenAI types
        new_message = types.Content(
            role="user",
            parts=[types.Part(text=request.message)]
        )
        
        full_response = ""
        # Run the agent through the official ADK runner
        async for event in runner.run_async(
            user_id=request.user_id,
            session_id=request.session_id,
            new_message=new_message
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        full_response += part.text
        
        if not full_response:
            # Fallback if no text was generated
            full_response = "I'm processing your request."
            
        return {"response": full_response}
    except Exception as e:
        print(f"Error in chat: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
