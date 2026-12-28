# Using Streamlit 🐍
# Vaqar's LLMs Generator - Chat Without Agents

A simple, lightweight Streamlit web application for interacting directly with OpenAI's LLMs without the overhead of agent frameworks.

![App Screenshot](images/jupyter_screenshot.png)

## Features

- **Direct LLM Interaction:** Send prompts directly to the OpenAI API using the `responses.create` endpoint.
- **No Agent Overhead:** Minimalist design without complex agentic loops, tools, or frameworks.
- **Environment Configuration:** Uses `.env` for secure management of API keys and model names.
- **Clean UI:** Simple, responsive interface built with Streamlit.
- **Error Handling:** Gracefully handles API errors and empty prompt submissions.

## Prerequisites

- Python 3.8+
- An OpenAI API Key
- A compatible OpenAI model name (e.g., `gpt-4o`, `gpt-4`, etc.)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vaqarhasan/agentic-ai-learning-lab.git
   cd 020-using_streamlit
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your environment variables:**
   Create a `.env` file in this folder (you can copy from `.env.example`):
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   MODEL_NAME=your_model_name_here
   ```

5. **Run the Streamlit application:**
   ```bash
   streamlit run using_streamlit.py

   
   ```

## Usage

Once running, your default browser will open at `http://localhost:8501`. Enter a prompt (e.g., *"Which city is the capital of Canada"*) and click **Generate** to see the LLM's response.

## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.


## Project Structure

```text
020-using_streamlit/
├── using_streamlit.py         # Main Streamlit application
├── requirements.txt           # Python dependencies
├── .gitignore                 # Git ignore file
├── .env.example               # Sample .env file
├── README.md                  # Project documentation
└── images/
    └── jupyter_screenshot.png # App preview screenshot

