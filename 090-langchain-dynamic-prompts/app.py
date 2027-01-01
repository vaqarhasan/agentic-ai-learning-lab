# ----------------------------- Import Required Libraries -----------------------------
from langchain.agents import create_agent
from langchain.agents.middleware import dynamic_prompt, ModelRequest
from dataclasses import dataclass

from dotenv import load_dotenv
import os
import streamlit as st

# ----------------------------- Load Environment Variables -----------------------------
load_dotenv("C:/myenv/prod/.env")

# ----------------------------- Load API Key -----------------------------
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("MODEL_NAME")

# -----------------------------
# Context Schema
# -----------------------------
@dataclass
class Context:
    user_role: str = "user"

# -----------------------------
# Dynamic Prompt Middleware
# -----------------------------
@dynamic_prompt
def role_based_prompt(request: ModelRequest) -> str:

    user_role = request.runtime.context.user_role

    base_prompt = "You are a helpful AI assistant."

    if user_role == "expert":
        return (
            f"{base_prompt} "
            "Provide detailed technical explanations with advanced concepts."
        )

    elif user_role == "beginner":
        return (
            f"{base_prompt} "
            "Explain concepts in simple language and avoid technical jargon."
        )

    return base_prompt


# -----------------------------
# Streamlit UI
# -----------------------------
st.title("Agent with Dynamic Prompt Generator - Vaqar")

user_query = st.text_input("Enter your query:")

role = st.selectbox(
    "Select User Role",
    ["beginner", "expert"]
)

# -----------------------------
# Seed few-shot toggle
# -----------------------------
include_seed = st.checkbox("Include seed few-shot messages", value=False)

# -----------------------------
# Generate Button
# -----------------------------
generate_btn = st.button("Generate")

# -----------------------------
# Create Agent
# -----------------------------
agent = create_agent(
    model=model_name,
    middleware=[role_based_prompt],
    context_schema=Context,
)

# -----------------------------
# Run Agent
# -----------------------------
if generate_btn and user_query:

    # Build the message list, optionally prepending seed few-shot messages
    messages = []

    if include_seed:
        messages.extend([
            {"role": "user", "content": "What is photosynthesis?"},
            {"role": "assistant", "content": "Photosynthesis is the process by which plants convert light energy into chemical energy."},
        ])

    messages.append({"role": "user", "content": user_query})

    result = agent.invoke(
        {"messages": messages},
        context=Context(user_role=role),
    )

    # Extract final response safely
    final_message = result["messages"][-1]

    # -----------------------------
    # Display Role Only
    # -----------------------------
    st.write("### Selected Role")
    st.success(role)

    # -----------------------------
    # Display Response
    # -----------------------------
    st.write("### Response")

    if hasattr(final_message, "content"):
        st.write(final_message.content)
    else:
        st.write(final_message)

    # -----------------------------
    # Debug: full message trace
    # -----------------------------
    with st.expander("Debug: full message trace"):
        st.write(result["messages"])