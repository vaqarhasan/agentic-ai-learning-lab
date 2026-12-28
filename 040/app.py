import os
import streamlit as st

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage

load_dotenv("C:/myenv/prod/.env")

model_name = os.getenv("MODEL_NAME")
model = init_chat_model(model_name)

context = """
XBrand Company Information:
 1. Contact Number:
 The contact number for XBrand Company is +1-800-123-4567.

 2. Email:
 The email address for XBrand Company is support@xbrand.com.

 3. Location:
 XBrand Company is located in New York.

 4. Founded:
 XBrand Company was founded in 2010.
"""

system_msg = SystemMessage(
"""
You are an AI assistant for XBrand Company.If the user's question cannot be answered using the context,respond exactly:
"I don't have that information in the provided context."
"""
)


# ============================================================
# 5. Streamlit UI
# ============================================================
st.title("XBrand AI Assistant")
st.write("Ask a question about XBrand Company. ""The assistant will answer only from the provided context.")

user_question = st.text_input("Enter your question:")

if st.button("Generate Response"):

    if not user_question.strip():
        st.warning("Please enter a question.")
    else:
        human_msg = HumanMessage(
            f"""
Context:
--------------------
{context}
--------------------

User Question:
{user_question}
"""
        )

        try:
            result = model.invoke(
                [
                    system_msg,
                    human_msg
                ]
            )

            st.subheader("AI Response")
            st.write(result.content)
        except Exception as e:
            st.error(f"Error while calling the model: {e}")