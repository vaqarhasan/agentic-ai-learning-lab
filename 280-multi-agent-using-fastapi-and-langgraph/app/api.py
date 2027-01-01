from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.graph import MODEL_NAME, ask_agent

app = FastAPI(
    title="LangGraph Multi-Agent API",
    description="FastAPI endpoints backed by a LangGraph multi-agent workflow.",
    version="1.0.0",
)

class AgentRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="Question for the selected agent.")
    agent: Literal["analytics", "summary"] | None = Field(
        default=None,
        description="Required for the unified /agent endpoint.",
    )

class AgentResponse(BaseModel):
    agent: str
    response: str

@app.get("/")
def root():
    return {
        "message": "LangGraph Multi-Agent FastAPI service is running.",
        "docs": "/docs",
        "endpoints": ["/analyticsagent", "/summaryagent", "/agent", "/health"],
    }

@app.get("/health")
def health():
    return {"status": "ok", "orchestration": "LangGraph", "model": MODEL_NAME}

def run(agent_type: Literal["analytics", "summary"], body: AgentRequest):
    try:
        answer = ask_agent(agent_type, body.prompt.strip())
        return AgentResponse(agent=agent_type, response=answer)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

@app.post("/analyticsagent", response_model=AgentResponse)
def analytics_endpoint(body: AgentRequest):
    return run("analytics", body)

@app.post("/summaryagent", response_model=AgentResponse)
def summary_endpoint(body: AgentRequest):
    return run("summary", body)

@app.post("/agent", response_model=AgentResponse)
def unified_endpoint(body: AgentRequest):
    if body.agent is None:
        raise HTTPException(status_code=400, detail="Set agent to 'analytics' or 'summary'.")
    return run(body.agent, body)
