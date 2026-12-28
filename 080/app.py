from langchain.agents import create_agent

from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv("C:/myenv/prod/.env")   # Load env variables

# Get API key and model name
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("MODEL_NAME")
