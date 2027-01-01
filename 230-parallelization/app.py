# -----------------------------
# Import Essential Libraries
# -----------------------------
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, List
from IPython.display import Image, display

from dotenv import load_dotenv
import os

# -----------------------------
# Load .env variables
# -----------------------------
load_dotenv()

#-----------------------------
# Define LLM Model
#-----------------------------
model = os.getenv('MODEL_NAME') 
llm = ChatOpenAI(model=model)

# -----------------------------
# State
# -----------------------------
class State(TypedDict):
    product: str
    sentiment: str
    pros: str
    cons: str
    summary: str
    final_report: str

# -----------------------------
# Parallel Nodes
# -----------------------------

def analyze_sentiment(state: State):
    msg = llm.invoke(f"Give sentiment (positive/negative/mixed) for reviews of {state['product']}")
    return {"sentiment": msg.content}


def extract_pros(state: State):
    msg = llm.invoke(f"List key advantages of {state['product']} from typical user reviews")
    return {"pros": msg.content}


def extract_cons(state: State):
    msg = llm.invoke(f"List key disadvantages of {state['product']} from typical user reviews")
    return {"cons": msg.content}


def summarize(state: State):
    msg = llm.invoke(f"Summarize overall user opinion of {state['product']}")
    return {"summary": msg.content}


# -----------------------------
# Merge Node (after parallel work)
# -----------------------------
def build_report(state: State):
    msg = llm.invoke(
        "Combine the following analysis into a structured review report:\n\n"
        f"Sentiment: {state['sentiment']}\n"
        f"Pros: {state['pros']}\n"
        f"Cons: {state['cons']}\n"
        f"Summary: {state['summary']}\n\n"
        "Format it like a professional product review."
    )
    return {"final_report": msg.content}


# -----------------------------
# Build Graph
# -----------------------------
workflow = StateGraph(State)

# Parallel branches
workflow.add_node("sentiment", analyze_sentiment)
workflow.add_node("pros", extract_pros)
workflow.add_node("cons", extract_cons)
workflow.add_node("summary", summarize)

# Merge node
workflow.add_node("build_report", build_report)


# -----------------------------
# Entry → Parallel Fan-out
# -----------------------------
workflow.add_edge(START, "sentiment")
workflow.add_edge(START, "pros")
workflow.add_edge(START, "cons")
workflow.add_edge(START, "summary")


# -----------------------------
# Fan-in → Merge
# -----------------------------
workflow.add_edge("sentiment", "build_report")
workflow.add_edge("pros", "build_report")
workflow.add_edge("cons", "build_report")
workflow.add_edge("summary", "build_report")


# End
workflow.add_edge("build_report", END)


# -----------------------------
# Compile
# -----------------------------
chain = workflow.compile()


# -----------------------------
# Visualize
# -----------------------------
display(Image(chain.get_graph().draw_mermaid_png()))


# -----------------------------
# Run
# -----------------------------
state = chain.invoke({"product": "iPhone 15"})


# -----------------------------
# Output
# -----------------------------
print("\n===== SENTIMENT =====\n", state["sentiment"])
print("\n===== PROS =====\n", state["pros"])
print("\n===== CONS =====\n", state["cons"])
print("\n===== SUMMARY =====\n", state["summary"])
print("\n===== FINAL REPORT =====\n", state["final_report"])