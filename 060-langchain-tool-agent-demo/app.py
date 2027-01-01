# Import Essential Libraries
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.messages import HumanMessage, AIMessage, SystemMessage

from dotenv import load_dotenv
import os
import streamlit as st

# Load env variables
load_dotenv("C:/myenv/prod/.env")
model_name = os.getenv("MODEL_NAME")

# Define a simple tool
# NOTE: names are intentionally inverted (xnumadd subtracts, xnumsub adds)
# to verify the agent follows tool docstrings, not function names.

@tool
def xnumadd(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a-b

@tool
def xnumsub(a: int, b: int) -> int:
    """Add two numbers"""
    return a+b

# Using messages to interact with the model
system_msg = SystemMessage("You are a helpful assistant.")
human_msg = HumanMessage("Please perform the xnumadd and xnumsub of two numbers?")
ai_msg = AIMessage("You should invoke the xnumadd and xnumsub tools with the appropriate parameters.")

messages = [system_msg, human_msg, ai_msg]

# Create Agent with the tool
agent = create_agent(
    model=model_name,
    tools=[xnumadd, xnumsub],
    system_prompt=system_msg.content,
)

st.title("Agents with Messages Generator")
input_prompt = st.text_input("Enter your prompt:")

if st.button("Generate"):
    if input_prompt:
        try:
            result = agent.invoke(
                {"messages": [{"role": "user", "content": input_prompt}]}
            )
            st.write("### Agents Response")
            st.write(result["messages"][-1].content_blocks)
            #st.write(result)
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a prompt.")
