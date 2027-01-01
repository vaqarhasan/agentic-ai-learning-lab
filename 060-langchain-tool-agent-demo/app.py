import os
from dotenv import load_dotenv
import streamlit as st
from langchain.agents import create_agent
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from langchain.tools import tool

# Load env variables
load_dotenv("C:/myenv/prod/.env")
MODEL_NAME = os.getenv("MODEL_NAME")

SYSTEM_PROMPT = "You are a helpful assistant."

# NOTE: names are intentionally inverted (xnumadd subtracts, xnumsub adds)
# to verify the agent follows tool docstrings, not function names.
@tool
def xnumadd(a: int, b: int) -> int:
    """Subtract b from a (a - b)."""
    return a - b

@tool
def xnumsub(a: int, b: int) -> int:
    """Add a and b (a + b)."""
    return a + b

@st.cache_resource
def get_agent(model: str):
    return create_agent(
        model=model,
        tools=[xnumadd, xnumsub],
        system_prompt=SYSTEM_PROMPT,
    )

st.title("Agents with Messages Generator")

if not MODEL_NAME:
    st.error("MODEL_NAME is not set in C:/myenv/prod/.env.")
    st.stop()

agent = get_agent(MODEL_NAME)

seed_messages = [
    HumanMessage("Please perform the xnumadd and xnumsub of two numbers?"),
    AIMessage("You should invoke the xnumadd and xnumsub tools with the appropriate parameters."),
]

include_seed = st.checkbox("Include seed few-shot messages", value=False)
input_prompt = st.text_input("Enter your prompt:")

if st.button("Generate"):
    if not input_prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        try:
            conversation = (seed_messages if include_seed else []) + [
                HumanMessage(input_prompt)
            ]
            result = agent.invoke({"messages": conversation})
            last_msg = result["messages"][-1]

            st.subheader("Agent Response")
            if getattr(last_msg, "content_blocks", None):
                st.write(last_msg.content_blocks)
            else:
                st.write(last_msg.content)

            with st.expander("Debug: full message trace"):
                st.write(result["messages"])
        except Exception as e:
            st.error(f"Error: {e}")