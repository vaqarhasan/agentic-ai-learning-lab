# 02 - Using Streamlit 🦄
# Vaqar's LLMs Generator - Chat Without Agents

A simple, lightweight Streamlit web application for interacting directly with OpenAI's LLMs without the overhead of agent frameworks.

(images/jupyter_screenshot.png)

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
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name
