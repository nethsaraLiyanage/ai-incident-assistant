from fastapi import FastAPI
from app.schemas import IncidentRequest, IncidentResponse
from app.ai_service import analyze_incident
import json

app = FastAPI()

@app.post("/incidents/analyze", response_model=IncidentResponse)
def analyze(request: IncidentRequest):
    raw_response = analyze_incident(request.description)
    parsed = json.loads(raw_response)
    return parsed