from fastapi import APIRouter

from backend.schemas.requests import AgentRequest

router = APIRouter(
    prefix="/agents",
    tags=["AI Agents"]
)


# Check AI agent system status
@router.get("/status")
def agent_status():

    return {
        "success": True,
        "agent_system": "online",
        "available_agents": [
            "Inventory Agent",
            "Forecasting Agent",
            "Recommendation Agent"
        ]
    }


# Receive an AI agent request
@router.post("/execute")
def execute_agent(request: AgentRequest):

    return {
        "success": True,
        "agent_name": request.agent_name,
        "task": request.task,
        "status": "received",
        "message": "Agent request received successfully"
    }