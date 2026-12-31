# LangChain Messages Agent

A Streamlit + LangChain demo agent that calculates distances between known points using a custom `@tool`, and strictly enforces a fallback response when a query falls outside its provided context.

![Distance query success](images/output1.png)

*Successful tool invocation for a known point pair.*

![Fallback response](images/output2.png)

*Guardrail in action — out-of-context queries return the exact fallback message.*

## Features

- Built with **LangChain** `create_agent` and message-based architecture
- Custom **`@tool`** (`calculate_distance`) with a lookup stub for known point pairs
- **Strict fallback guardrail** via `SystemMessage` — refuses to hallucinate out-of-context answers
- **Streamlit** UI with clean text extraction from `content_blocks` (no raw JSON dumps)
- Environment-based configuration via `python-dotenv`

## Prerequisites

- Python 3.12+
- An OpenAI API key (or any compatible LangChain model provider)
- A compatible model name (e.g., `gpt-4o`, `gpt-4`, etc.)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vaqarhasan/langchain-distance-agent.git
   cd 050-langchain-messages-agent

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
1. Once running, your browser will open at http://localhost:8501.
2. Enter a prompt in the text box.
3. Click Generate.
4. View the agent's response below.

Example Prompts
- "What is the distance from Point A to Point B?"	Calls calculate_distance tool → "The distance from Point A to Point B is 10 miles."
- "What is the distance between Toronto and Montreal?"	Not in context → "I don't have that information in the provided context."

## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.


## Project Structure

```text
050-langchain-messages-agent/
├── app.py         	# Main Streamlit application
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore file
├── .env.example        # Sample .env file
├── README.md           # Project documentation
└── images/
    ├── output1.png     # Screenshot: successful distance query
    └── output2.png     # Screenshot: guardrail fallback response   