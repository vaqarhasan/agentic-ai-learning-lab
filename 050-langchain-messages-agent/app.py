import os
import math
from dotenv import load_dotenv
import streamlit as st
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.messages import SystemMessage

# Load environment variables
load_dotenv("C:/myenv/prod/.env")
model_name = os.getenv("MODEL_NAME")


# Define the distance tool
@tool
def calculate_distance(point_a: str, point_b: str) -> str:
    """Calculate the distance between two named points."""
    # Example lookup/stub — replace with a real geocoding/maps API call
    known_distances = {
        ("point a", "point b"): "10 miles",
    }
    key = (point_a.strip().lower(), point_b.strip().lower())
    reverse_key = (point_b.strip().lower(), point_a.strip().lower())

    if key in known_distances:
        return f"Distance from {point_a} to {point_b} is {known_distances[key]}."
    if reverse_key in known_distances:
        return f"Distance from {point_b} to {point_a} is {known_distances[reverse_key]}."

    return "DISTANCE_UNKNOWN"


# System prompt with strict fallback rule
SYSTEM_PROMPT = (
    "You are a helpful assistant for calculating distances between two points. "
    "Use the calculate_distance tool when asked about distances. "
    "If a user's question cannot be answered using the provided context, "
    "respond exactly: 'I don't have that information in the provided context.'"
)

# Create the agent
agent = create_agent(
    model=model_name,
    system_prompt=SYSTEM_PROMPT,
    tools=[calculate_distance],
)


def extract_text(result) -> str:
    """Extract plain text from the agent's final message content blocks."""
    content_blocks = result["messages"][-1].content_blocks
    if isinstance(content_blocks, str):
        return content_blocks

    texts = []
    for block in content_blocks:
        if isinstance(block, dict):
            if block.get("type") == "text":
                texts.append(block.get("text", ""))
        elif isinstance(block, str):
            texts.append(block)

    return "\n".join(t for t in texts if t).strip() or str(content_blocks)


# Streamlit UI
st.set_page_config(page_title="Distance Agent", page_icon="📏")
st.title("Distance Agent with Messages Generator")
st.caption(
    "Ask about distances between known points. Out-of-context questions "
    "will trigger the strict fallback response."
)

input_prompt = st.text_input(
    "Enter your prompt:",
    placeholder="e.g., What is the distance from Point A to Point B?",
)

if st.button("Generate"):
    if input_prompt.strip():
        try:
            with st.spinner("Thinking..."):
                result = agent.invoke(
                    {"messages": [{"role": "user", "content": input_prompt}]}
                )
            st.write("### Agent's Response")
            st.write(extract_text(result))
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a prompt.")