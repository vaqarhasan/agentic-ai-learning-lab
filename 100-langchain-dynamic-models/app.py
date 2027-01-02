import streamlit as st
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from langchain.agents import create_agent

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv("C:/myenv/prod/.env")

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Dynamic Model Routing Agent")
st.title("Dynamic Model Routing Agent - Vaqar")

user_prompt = st.text_area("Enter your Prompt")

# User-controlled temperature
temperature = st.slider(
    "Adjust Temperature",
    min_value=0.0,
    max_value=2.0,
    value=0.7,
    step=0.1,
    help="Lower values favor consistency; higher values allow more variation."
)

st.caption(f"Selected Temperature: {temperature:.1f}")

# -----------------------------
# Optional seed few-shot messages
# -----------------------------
include_seed = st.checkbox("Include seed few-shot messages", value=False)

# -----------------------------
# Dynamic Model Selection
# -----------------------------
def select_model(prompt: str) -> str:
    text = prompt.lower()

    beginner_keywords = [
        "beginner", "simple", "easy", "basic", "explain simply"
    ]

    expert_keywords = [
        "expert", "advanced", "architecture",
        "optimize", "production", "scalable"
    ]

    if any(word in text for word in expert_keywords):
        return "gpt-5.5"

    if any(word in text for word in beginner_keywords):
        return "gpt-4o-mini"

    return "gpt-4o-mini"


# -----------------------------
# Generate Button
# -----------------------------
if st.button("Generate Response"):

    if not user_prompt.strip():
        st.warning("Please enter a prompt")

    else:
        try:
            # Select model dynamically
            selected_model = select_model(user_prompt)

            st.success(f"Selected Model: {selected_model}")
            st.info(f"User-selected Temperature: {temperature:.1f}")

            # Initialize LLM with user-selected temperature
            llm = init_chat_model(
                model=selected_model,
                model_provider="openai",
                temperature=temperature,
            )

            # Create Agent
            agent = create_agent(
                model=llm,
                system_prompt="You are a helpful assistant that provides responses based on the user's prompt. "
                "Use the model's higher capabilities to generate accurate and relevant answers."
                "Understand the intent of the {user_prompt} and select the model proper {selected_model}  to overwrite the model based on the intent of question"
            )

            # Build message list (optionally prepend seed few-shot messages)
            messages = []

            if include_seed:
                messages.extend([
                    {
                        "role": "user",
                        "content": "Explain what a Python list is in simple terms.",
                    },
                    {
                        "role": "assistant",
                        "content": "A Python list is an ordered collection of items. "
                                   "You can think of it like a shopping list where you can "
                                   "add, remove, or change items, and the order matters.",
                    },
                    {
                        "role": "user",
                        "content": "How do I reverse a list in Python?",
                    },
                    {
                        "role": "assistant",
                        "content": "You can reverse a list in place with `my_list.reverse()`, "
                                   "or create a reversed copy with `my_list[::-1]`.",
                    },
                ])

            messages.append({
                "role": "user",
                "content": user_prompt,
            })

            # Invoke Agent
            result = agent.invoke({"messages": messages})

            # Display Response
            final_response = result["messages"][-1].content

            st.write("## Agent Response")
            st.write(final_response)

            # Debug: full message trace
            with st.expander("Debug: full message trace"):
                st.write(result["messages"])

        except Exception as e:
            st.error(f"Error: {str(e)}")
"""
How the user controls temperature
Adjust Temperature
0.7
0.0 — Consistent
1.0 — Balanced
2.0 — More varied
"""