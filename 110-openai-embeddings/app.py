# https://developers.openai.com/api/docs/guides/embeddings

# ---------------------Import necessary libraries---------------------
from openai import OpenAI
from dotenv import load_dotenv
import os
import streamlit as st

# --------------------- Load API Key -------------------------
load_dotenv("C:/myenv/prod/.env")

# --------------------- Load Environment Variables ---------------------
api_key = os.getenv("OPENAI_API_KEY")
embedding_model_name = os.getenv("EMBEDDING_MODEL_NAME")

#---------------------OpenAI Client---------------------
client = OpenAI(api_key=api_key)

#---------------------Streamlit UI---------------------
st.title("Chat with LLMs without Agents- Generator")
input_prompt = st.text_input("Enter your prompt:")

if st.button("Generate"):
    if input_prompt:
        try:
            response = client.embeddings.create(
                model=embedding_model_name,
                input=input_prompt
            )

            st.write("### LLM Response")
            st.write(response.data[0].embedding)

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a prompt.")