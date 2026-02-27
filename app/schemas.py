from pydantic import BaseModel

class IncidentRequest(BaseModel):
    description: str


class IncidentResponse(BaseModel):
    priority: str
    category: str
    possibleRootCause: str
    recommendedAction: str