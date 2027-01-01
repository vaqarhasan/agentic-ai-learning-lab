import json
import os
from pathlib import Path
from typing import Annotated, Literal, TypedDict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from dotenv import load_dotenv
from langchain_core.messages import AnyMessage, HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

load_dotenv()
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)
CSV_PATH = DATA_DIR / "mtcars.csv"
PDF_PATH = DATA_DIR / "ev.pdf"
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4.1-mini")

if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("OPENAI_API_KEY is missing. Copy .env.example to .env and configure it.")

@tool
def read_csv_data(query: str = "Read the complete dataset") -> str:
    """Read the supplied mtcars CSV dataset and return its columns and records."""
    if not CSV_PATH.exists():
        return f"CSV file not found: {CSV_PATH}"
    try:
        df = pd.read_csv(CSV_PATH)
        return f"Columns: {', '.join(map(str, df.columns))}\nRows: {len(df)}\nData:\n{df.to_string(index=False)}"
    except Exception as exc:
        return f"CSV read error: {exc}"

@tool
def read_pdf_text(query: str = "Extract PDF text") -> str:
    """Extract selectable text from data/ev.pdf."""
    if not PDF_PATH.exists():
        return f"PDF file not found: {PDF_PATH}"
    try:
        from pypdf import PdfReader
        reader = PdfReader(str(PDF_PATH))
        pages = [f"Page {i}:\n{page.extract_text() or ''}" for i, page in enumerate(reader.pages, 1)]
        content = "\n\n".join(pages).strip()
        return content[:15000] if content else "No extractable text found in the PDF."
    except Exception as exc:
        return f"PDF read error: {exc}"

AgentType = Literal["analytics", "summary"]
class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    agent_type: AgentType

llm = ChatOpenAI(model=MODEL_NAME, temperature=0)
analytics_llm = llm.bind_tools([read_csv_data])
summary_llm = llm.bind_tools([read_pdf_text])

ANALYTICS_PROMPT = """You are the Data Analytics Agent. Use read_csv_data for questions about the supplied CSV.
Ground numerical claims in the actual data. Never invent figures. Use create_bar_chart when the user asks
for a chart. Explain your analysis clearly."""
SUMMARY_PROMPT = """You are the PDF Summary Agent. Call read_pdf_text before answering questions about the PDF.
Base your answer only on extracted PDF content. Do not invent missing facts."""

def analytics_agent(state: AgentState):
    return {"messages": [analytics_llm.invoke([SystemMessage(content=ANALYTICS_PROMPT), *state["messages"]])]}

def summary_agent(state: AgentState):
    return {"messages": [summary_llm.invoke([SystemMessage(content=SUMMARY_PROMPT), *state["messages"]])]}

def select_agent(state: AgentState):
    return "analytics_agent" if state["agent_type"] == "analytics" else "summary_agent"

def after_agent(state: AgentState):
    return "tools" if getattr(state["messages"][-1], "tool_calls", None) else END

def back_to_agent(state: AgentState):
    return select_agent(state)

builder = StateGraph(AgentState)
builder.add_node("analytics_agent", analytics_agent)
builder.add_node("summary_agent", summary_agent)
builder.add_node("tools", ToolNode([read_csv_data, read_pdf_text]))
builder.add_conditional_edges(START, select_agent, {
    "analytics_agent": "analytics_agent",
    "summary_agent": "summary_agent",
})
for node in ("analytics_agent", "summary_agent"):
    builder.add_conditional_edges(node, after_agent, {"tools": "tools", END: END})
builder.add_conditional_edges("tools", back_to_agent, {
    "analytics_agent": "analytics_agent",
    "summary_agent": "summary_agent",
})
graph = builder.compile()

def ask_agent(agent_type: AgentType, prompt: str) -> str:
    result = graph.invoke({
        "agent_type": agent_type,
        "messages": [HumanMessage(content=prompt)],
    })
    content = result["messages"][-1].content
    if isinstance(content, list):
        return "\n".join(x.get("text", str(x)) if isinstance(x, dict) else str(x) for x in content)
    return str(content)

def main():
    print("\n=== LANGGRAPH MULTI-AGENT APPLICATION ===")
    while True:
        print("\n1. Analytics Agent (CSV and charts)")
        print("2. PDF Summary Agent")
        print("Q. Quit")
        choice = input("Select: ").strip().lower()
        if choice in {"q", "quit", "exit"}:
            print("Goodbye.")
            return
        if choice not in {"1", "2"}:
            print("Choose 1, 2, or Q.")
            continue
        prompt = input("Enter your question: ").strip()
        if not prompt:
            print("Question cannot be empty.")
            continue
        agent_type: AgentType = "analytics" if choice == "1" else "summary"
        try:
            print("\n" + ask_agent(agent_type, prompt) + "\n")
        except Exception as exc:
            print(f"Agent error: {exc}")

if __name__ == "__main__":
    main()
