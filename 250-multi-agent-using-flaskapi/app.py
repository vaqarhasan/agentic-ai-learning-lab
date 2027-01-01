# -------------------- IMPORTS --------------------
import os
import json
import matplotlib.pyplot as plt
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from pathlib import Path

from langchain.tools import tool
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

# -------------------- LOAD ENV --------------------
load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME")

# -------------------- INIT APP --------------------
app = Flask(__name__)

# -------------------- FILE PATHS --------------------
BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "data" / "mtcars.csv"
PDF_PATH = BASE_DIR / "data" / "ev.pdf"

# -------------------- TOOLS --------------------
@tool
def read_csv_data(query: str) -> str:
    """Read CSV data and return content"""
    try:
        with open(CSV_PATH, "r") as f:
            return f.read()
    except Exception as e:
        return f"Error: {e}"

@tool
def read_pdf_text(query: str) -> str:
    """Read PDF and return extracted text"""
    try:
        from PyPDF2 import PdfReader

        reader = PdfReader(str(PDF_PATH))
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text[:4000]  # limit tokens

    except Exception as e:
        return f"Error reading PDF: {e}"


# -------------------- LLM --------------------
llm = ChatOpenAI(model=MODEL_NAME)

# -------------------- AGENTS --------------------

# Analytics Agent
analytics_agent = create_agent(
    model=llm,
    tools=[read_csv_data],
    system_prompt=(
        "You are a Data Analytics Agent.\n"
        "- Use tools to read CSV data.\n"
        "- Only generate bar charts when appropriate.\n"
        "- If task is unrelated, say you don't know."
    ),
)

# Summary Agent
summary_agent = create_agent(
    model=llm,
    tools=[read_pdf_text],
    system_prompt=(
        "You are a Summary Agent.\n"
        "Read the PDF and generate concise summaries."
    ),
)

# -------------------- ROUTES --------------------

@app.route('/')
def home():
    return "LangChain Multi-Agent API Running"


@app.route('/analyticsagent', methods=['POST'])
def analytics():
    data = request.get_json()

    if not data or "prompt" not in data:
        return jsonify({"error": "Missing prompt"}), 400

    try:
        result = analytics_agent.invoke({
            "messages": [{"role": "user", "content": data["prompt"]}]
        })

        response = result["messages"][-1].content

        return jsonify({"response": response})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/summaryagent', methods=['POST'])
def summary():
    data = request.get_json()

    if not data or "prompt" not in data:
        return jsonify({"error": "Missing prompt"}), 400

    try:
        result = summary_agent.invoke({
            "messages": [{"role": "user", "content": data["prompt"]}]
        })

        response = result["messages"][-1].content

        return jsonify({"response": response})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# -------------------- RUN --------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5000)



#from pypdf import PdfReader

# Open the PDF file
#reader = PdfReader("profile.pdf")

# Get total number of pages
#number_of_pages = len(reader.pages)

# Extract text from the first page
#text = reader.pages[0].extract_text()
#print(text)