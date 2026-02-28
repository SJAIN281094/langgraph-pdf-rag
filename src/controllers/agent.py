from fastapi import APIRouter, Request
from src.services.agent import AgentService

router = APIRouter(prefix="/agent", tags=["Agent"])

@router.post("/ask")
async def ask(request: Request):
    body = await request.json()
    query = body.get("query")
    agent_service = AgentService()
    response = agent_service.ask(query)
    return {"response": response }


@router.post("/query")
async def query(request: Request):
    body = await request.json()
    query = body.get("query")
    agent_service = AgentService()
    response = agent_service.ask_with_workflow(query)
    return {"response": response }  