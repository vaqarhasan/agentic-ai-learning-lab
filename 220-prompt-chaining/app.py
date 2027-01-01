# -----------------------------
# Import Essential Libraries
# -----------------------------
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from IPython.display import Image, display

from dotenv import load_dotenv
import os

# ----------------------------- 
# Load .env variables
# -----------------------------
load_dotenv()

# -----------------------------
# Define LLM Model
# -----------------------------
model = os.getenv('MODEL_NAME') 
llm = ChatOpenAI(model=model)

# -----------------------------
# State Definition
# -----------------------------
class State(TypedDict):
    destination: str
    itinerary: str
    improved_itinerary: str
    final_itinerary: str

# -----------------------------
# Nodes
# -----------------------------
def generate_itinerary(state: State):
    """Generate initial itinerary"""
    msg = llm.invoke(
        f"Create a simple 3-day travel itinerary for {state['destination']}. "
        "Include morning, afternoon, and evening activities."
    )
    return {"itinerary": msg.content}


def check_itinerary(state: State):
    """Check if itinerary is structured properly"""

    required_keywords = ["day", "morning", "afternoon", "evening"]

    if all(k in state["itinerary"].lower() for k in required_keywords):
        return "Pass"
    return "Fail"


def improve_itinerary(state: State):
    """Improve structure and add richer details"""
    msg = llm.invoke(
        "Improve this travel itinerary by adding better structure, local experiences, "
        "food suggestions, and smoother flow:\n\n"
        f"{state['itinerary']}"
    )
    return {"improved_itinerary": msg.content}


def polish_itinerary(state: State):
    """Make it sound like a travel blog"""
    msg = llm.invoke(
        "Rewrite this itinerary in an engaging travel blog style, "
        "make it exciting and immersive:\n\n"
        f"{state['improved_itinerary']}"
    )
    return {"final_itinerary": msg.content}


# -----------------------------
# Build Graph
# -----------------------------

workflow = StateGraph(State)

# Add nodes
workflow.add_node("generate_itinerary", generate_itinerary)
workflow.add_node("improve_itinerary", improve_itinerary)
workflow.add_node("polish_itinerary", polish_itinerary)

# Entry point
workflow.add_edge(START, "generate_itinerary")

# Conditional routing
workflow.add_conditional_edges(
    "generate_itinerary",
    check_itinerary,
    {
        "Fail": "improve_itinerary",
        "Pass": END
    }
)

# Linear flow after improvement
workflow.add_edge("improve_itinerary", "polish_itinerary")
workflow.add_edge("polish_itinerary", END)

# Compile graph
chain = workflow.compile()

# -----------------------------
# Run Example
# -----------------------------
state = chain.invoke({"destination": "Japan"})

# -----------------------------
# Output
# -----------------------------
print("\n========================")
print("INITIAL ITINERARY")
print("========================\n")
print(state.get("itinerary", ""))

if "improved_itinerary" in state:
    print("\n========================")
    print("IMPROVED ITINERARY")
    print("========================\n")
    print(state["improved_itinerary"])

    print("\n========================")
    print("FINAL ITINERARY")
    print("========================\n")
    print(state["final_itinerary"])
else:
    print("\n========================")
    print("FINAL ITINERARY")
    print("========================\n")
    print(state["itinerary"])