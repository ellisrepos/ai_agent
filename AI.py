from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel
import asyncio

MOCK_EHR = {
    "Ellis": {"id": "PAT-001", "insurance": "UnitedHealth", "status": "Active", "preferred_specialty": "Dermatology"},
    "Jenny": {"id": "PAT-002", "insurance": "Kaiser", "status": "Inactive", "preferred_specialty": "Orthopedics"}
}


class CallRequest(BaseModel):
    transcript: str
    name: str
    caller_id: str = "unknown"

app = FastAPI()

@app.post("/process-call")
async def handle_call(request: dict, response: Response):
    response.headers["ngrok-skip-browser-warning"] = "true"
    # Log what Vapi is sending to see it in terminal
    print(f"--- Incoming Vapi Message --")
    message = request.get("message", {})
    msg_type = message.get("type")

    # Extract the transcript
    transcript = message.get("transcript", "")
    print(f"Type: {msg_type} | Transcript: {transcript}")

    return {
        "assistant": {
            "model": {"model": "gpt-4-turbo"},
            "firstMessage": "Hello! I am the Assistant. How can I help you today?"
        }
    }

    
async def get_ehr_data(name: str):
    await asyncio.sleep(1)
    return MOCK_EHR.get(name, {"id": "NEW", "preferred_specialty": "General"})
    
async def get_ai_response(transcript: str):
    await asyncio.sleep(1)
    return f"I understand you said: {transcript}"

@app.post("/process-call-v2")
async def handle_call_opt(request: CallRequest):
    ehr_data, ai_greeting = await asyncio.gather(
        get_ehr_data(request.name), 
        get_ai_response(request.transcript)
    )

    priority = 1 if "emergency" in request.transcript.lower() else 5

    return {
        "patient_info": ehr_data,
        "ai_response": ai_greeting,
        "status": "SUCCESS",
        "priority_level": priority,
        "metadata": {"caller_id": request.caller_id}
    }