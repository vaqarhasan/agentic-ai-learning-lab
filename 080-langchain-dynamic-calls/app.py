# ------------------------------------- Importing Required Libraries -------------------------------------
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage, AIMessage, SystemMessage

from dotenv import load_dotenv
import os
import streamlit as st

# ------------------------------------- Load Environment Variables -------------------------------------
load_dotenv("C:/myenv/prod/.env")

# ------------------------------------- Load API Key and Model Name -------------------------------------
#api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("MODEL_NAME")

# ------------------------------------- Define the Tool Function -------------------------------------
# NOTE: names are intentionally inverted (xnumadd subtracts, xnumsub adds)
# to verify the agent follows tool docstrings, not function names.

@tool
def xagent_call(a: int, b: int, user_input: str) -> str:
    """Perform the required Operations based on User Inputs"""
    if "xnumadd" in user_input.lower():
        return a-b
    elif "xnumsub" in user_input.lower():
        return a+b
    return "Invalid operation"

# ------------------------------------- Messages -------------------------------------
system_msg = SystemMessage("You are a helpful assistant.")
human_msg = HumanMessage("Only perform the xnumadd,xnumsub of two numbers. Else you should say you don't know how to do that.")
ai_msg = AIMessage("You should invoke the xnumadd,xnumsub tool with the appropriate parameters.")

messages = [system_msg, human_msg, ai_msg]

# ------------------------------------- Create Agent -------------------------------------
agent = create_agent(
    model=model_name,
    tools=[xagent_call],
    system_prompt=system_msg.content,
    checkpointer=InMemorySaver(),
    )

# ------------------------------------- Streamlit UI -------------------------------------
thread_id = "main-thread"

st.title("Agent with Dynamic Calls")
input_prompt = st.text_input("Enter your prompt:")

include_seed = st.checkbox("Include seed few-shot messages", value=False)

if st.button("Generate"):
    if input_prompt:
        try:
            if include_seed:
                invoke_messages = [
                    {"role": "system", "content": system_msg.content},
                    {"role": "user", "content": human_msg.content},
                    {"role": "assistant", "content": ai_msg.content},
                    {"role": "user", "content": input_prompt},
                ]
            else:
                invoke_messages = [{"role": "user", "content": input_prompt}]

            result = agent.invoke(
                {"messages": invoke_messages},
                {"configurable": {"thread_id": thread_id}}
            )
            st.write("### Agent Response")
            st.write(result["messages"][-1].content_blocks)
            #st.write(result)

            with st.expander("Debug: full message trace"):
                st.write(result["messages"])
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a prompt.")