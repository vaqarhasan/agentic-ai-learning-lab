# -------------------------- Importing Required Libraries -----------------------
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage, AIMessage, SystemMessage

from dotenv import load_dotenv
import os
import streamlit as st

# --------------------- Load Environment Variables ---------------------
load_dotenv("C:/myenv/prod/.env")

# --------------------- Load API Key -------------------------
model_name = os.getenv("MODEL_NAME")

# -------------------------- Define Tools --------------------------
# NOTE: names are intentionally inverted (xnumadd subtracts, xnumsub adds)
# to verify the agent follows tool docstrings, not function names.

@tool
def xnumadd(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

@tool
def xnumsub(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@tool
def xhello(name: str) -> str:
    """Greets the user by name."""
    return f"Hello {name}, nice to meet you!"

@tool
def xthanks(name: str) -> str:
    """Thanking the user by name."""
    return f"{name} has been thanked!"

# -------------------------- Seed Messages --------------------------
system_msg = SystemMessage("You are a helpful assistant.")
human_msg = HumanMessage(
    "Only perform the xnumadd,xnumsub of two numbers. Greet user by name and thank user by name."
    "Else you should say you don't know how to do that."
)
ai_msg = AIMessage("You should invoke the xnumadd,xnumsub tool with the appropriate parameters.")

# Seed few-shot messages (excluding system, since system_prompt handles it)
seed_messages = [
    {"role": "user", "content": human_msg.content},
    {"role": "assistant", "content": ai_msg.content},
]

# -------------------------- Create Agent --------------------------
@st.cache_resource
def get_agent():
    return create_agent(
        model=model_name,
        tools=[xhello, xnumadd, xnumsub, xthanks],
        system_prompt=system_msg.content,
        checkpointer=InMemorySaver(),
    )

agent = get_agent()

thread_id = "main-thread"

# -------------------------- Streamlit UI --------------------------
st.title("LangChain Agent Memory Demo")

include_seed = st.checkbox("Include seed few-shot messages", value=False)

input_prompt = st.text_input("You:", key="user_input")

if st.button("Send") and input_prompt.strip():
    # Build the message list for this turn
    new_messages = []
    if include_seed:
        new_messages.extend(seed_messages)
    new_messages.append({"role": "user", "content": input_prompt})

    try:
        result = agent.invoke(
            {"messages": new_messages},
            {"configurable": {"thread_id": thread_id}},
        )

        st.write("Agent:", result["messages"][-1].content)

        with st.expander("Debug: full message trace"):
            st.write(result["messages"])

    except Exception as e:
        st.error(f"Error: {e}")