# -------------------- IMPORTS --------------------
import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from langchain.tools import tool
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

import uvicorn

# -------------------- LOAD ENV --------------------
load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME")

# -------------------- INIT APP --------------------
app = FastAPI(title="LangChain Multi-Agent API")

# -------------------- FILE PATHS --------------------
BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "data" / "mtcars.csv"
PDF_PATH = BASE_DIR / "data" / "ev.pdf"

# -------------------- SCHEMAS --------------------
class PromptRequest(BaseModel):
    prompt: str = Field(..., min_length=1, description="The prompt to send to the agent")

class AgentResponse(BaseModel):
    response: str

# -------------------- TOOLS --------------------
@tool
def read_csv_data(query: str) -> str:
    """Read CSV data and return content"""
    try:
        with open(CSV_PATH, "r") as f:
            return f.read()
    except Exception as e:
        return f"Error: {e}"

@tool
def read_pdf_text(query: str) -> str:
    """Read PDF and return extracted text"""
    try:
        from PyPDF2 import PdfReader

        reader = PdfReader(str(PDF_PATH))
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text[:4000]  # limit tokens

    except Exception as e:
        return f"Error reading PDF: {e}"

# -------------------- LLM --------------------
llm = ChatOpenAI(model=MODEL_NAME)

# -------------------- AGENTS --------------------
# Analytics Agent
analytics_agent = create_agent(
    model=llm,
    tools=[read_csv_data],
    system_prompt=(
        "You are a Data Analytics Agent.\n"
        "- Use tools to read CSV data.\n"
        "- Only generate bar charts when appropriate.\n"
        "- If task is unrelated, say you don't know."
    ),
)

# Summary Agent
summary_agent = create_agent(
    model=llm,
    tools=[read_pdf_text],
    system_prompt=(
        "You are a Summary Agent.\n"
        "Read the PDF and generate concise summaries."
    ),
)

# -------------------- ROUTES --------------------
@app.get("/")
def home():
    return {"message": "LangChain Multi-Agent API Running"}

@app.post("/analyticsagent", response_model=AgentResponse)
def analytics(request: PromptRequest):
    try:
        result = analytics_agent.invoke({
            "messages": [{"role": "user", "content": request.prompt}]
        })
        response = result["messages"][-1].content
        return AgentResponse(response=response)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/summaryagent", response_model=AgentResponse)
def summary(request: PromptRequest):
    try:
        result = summary_agent.invoke({
            "messages": [{"role": "user", "content": request.prompt}]
        })
        response = result["messages"][-1].content
        return AgentResponse(response=response)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# -------------------- RUN --------------------
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)

# uvicorn app:app --reload --host 0.0.0.0 --port 8000