# LngChain Tool Agent Demo

![App Screenshot](images/output.png)

A simple interactive Streamlit app demonstrating how LangChain agents process structured messages (`SystemMessage`, `HumanMessage`, `AIMessage`) and select tools based on their **docstrings** rather than function names.

To verify this behavior, the two custom math tools have intentionally inverted names:
- **`xnumadd(a, b)`** — *subtracts* `b` from `a` (`a - b`)
- **`xnumsub(a, b)`** — *adds* `a` and `b` (`a + b`)

## Features

- **Docstring-Driven Tool Selection:** Demonstrates that the LLM relies on tool descriptions/docstrings instead of function names when deciding which tool to invoke.
- **Optional Few-Shot Seeding:** Includes a toggle (`Include seed few-shot messages`) to prepend sample `HumanMessage` / `AIMessage` context before your prompt.
- **Cached Agent Setup:** Uses `@st.cache_resource` so the LangChain agent isn't rebuilt on every Streamlit rerun.
- **Debug Message Trace:** Expandable **Debug: full message trace** section to inspect the raw message sequence and verify actual tool calls.
- **Interactive Streamlit UI:** Clean single-page interface for testing prompts and viewing structured `content_blocks` output.

## Prerequisites

- Python 3.12+
- An OpenAI API Key
- A compatible OpenAI model name (e.g., `gpt-4o`, `gpt-4`, etc.)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vaqarhasan/agentic-ai-learning-lab.git
   cd 060-langchain-tool-agent-demo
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
   streamlit run app.py
   ```

## Usage

Once running, your default browser will open at `http://localhost:8501`.

1. *(Optional)* Check **Include seed few-shot messages** to prepend the example `HumanMessage` and `AIMessage` exchange.
2. Enter a prompt (e.g., `a=10, b=3` or `Use xnumadd and xnumsub with a=10, b=3`).
3. Click **Generate** to see the agent's response.
4. Expand **Debug: full message trace** to confirm the agent invoked `xnumadd` for subtraction (`10 - 3 = 7`) and `xnumsub` for addition (`10 + 3 = 13`).

## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.

## Project Structure

```text
langchain-agents-with-messages/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore file
├── .env.example        # Sample .env file
├── README.md           # Project documentation
└── images/
    └── output.png      # App preview screenshot
```