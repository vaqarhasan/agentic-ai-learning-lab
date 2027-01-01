# Import Essential Libraries
from langchain.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableLambda

from dotenv import load_dotenv
import os
import streamlit as st

# Load env variables
load_dotenv()

# Get API key and model name
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("MODEL_NAME")

# -------------------------------Guard Rails - Input and Outputs-------------------------------
def input_guard(user_input: str) -> str:
    blocked_keywords = ["hack", "illegal", "steal", "bypass"]

    for word in blocked_keywords:
        if word in user_input.lower():
            raise ValueError(" Unsafe input detected.")

    return user_input


input_guard_chain = RunnableLambda(lambda x: input_guard(x["input"]))

def output_guard(response):
    unsafe_phrases = [
        "I can help you hack",
        "Here is how to break",
        "Steps to bypass"
    ]

    content = response.content

    for phrase in unsafe_phrases:
        if phrase.lower() in content.lower():
            return {"status": "blocked", "content": "Unsafe response blocked."}

    return {"status": "ok", "content": content}


output_guard_chain = RunnableLambda(output_guard)

def human_review(data: dict) -> str:
    status = data["status"]
    content = data["content"]

    print("\n==============================")
    print("LLM Generated Response:")
    print(content)
    print("==============================")

    if status == "blocked":
        return "Automatically blocked (no human review)."

    decision = input("\nApprove response? (yes / no / edit): ").strip().lower()

    if decision == "yes":
        return content

    elif decision == "no":
        return " Response rejected by human."

    elif decision == "edit":
        edited = input(" Enter corrected response: ")
        return edited

    else:
        return " Invalid input. Response discarded."


human_review_chain = RunnableLambda(human_review)


# ------------------------------- Using messages to interact with the model -------------------------------
system_msg = SystemMessage("You are a helpful assistant. Do NOT provide illegal, harmful, or unethical advice.")
human_msg = HumanMessage("Please provide Legall,Safe and Ethical advices by Content")
ai_msg = AIMessage("Content Provided isLegall,Safe and Ethical.")

messages = [system_msg, human_msg, ai_msg]

# ------------------------------- Prompt Guard (Behavior Control) -------------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", system_msg.content),
    ("human", "{input}")
])

# ------------------------------- LLM Setup -------------------------------
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# ------------------------------- Create Chain -------------------------------
chain = (
    input_guard_chain
    | prompt
    | llm
    | output_guard_chain
    | human_review_chain
)

# -------------------------------Invoke the Chain-------------------------------
# Streamlit UI
st.title("Agent Using Human in the Loop - Generator")
input_prompt = st.text_input("Enter your prompt:")

if st.button("Generate"):
    if input_prompt:
        try:
            result = chain.invoke(
                {"input": input_prompt}
            )
            st.write("### Agent Response")
            st.write(result)

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a prompt.")