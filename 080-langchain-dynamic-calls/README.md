# LangChain Dynamic Calls

A simple, lightweight Streamlit web application powered by LangChain's tool-calling agent framework. It demonstrates how to define a custom tool, wire it into an agent with a system prompt, and invoke it from a clean Streamlit UI — including optional few-shot seed messages and a full debug message trace.

## 🚀 Features

- **Custom LangChain Tool** — A `@tool`-decorated function (`xagent_call`) that inspects the user's input and performs either `xnumadd` or `xnumsub` operations.
- **Agent Creation** — Uses `create_agent` with a `SystemMessage` prompt, the custom tool, and an `InMemorySaver` checkpointer to persist conversation state per `thread_id`.
- **Streamlit UI** — A single-page interface with a text input and a **Generate** button, so you can test prompts interactively.
- **Optional Few-Shot Seeding** — A checkbox ("Include seed few-shot messages") that, when enabled, prepends a `SystemMessage`, `HumanMessage`, and `AIMessage` pair to steer the model toward tool invocation. When unchecked, only the raw user prompt is sent.
- **Debug Message Trace** — A collapsible `st.expander` ("Debug: full message trace") that dumps the full `result["messages"]` list so you can inspect exactly what the agent received and produced.
- **Graceful Error Handling** — API errors are caught and surfaced via `st.error`, and empty prompts trigger a `st.warning`.
- **Environment-Driven Configuration** — The model name is loaded from `.env` via `python-dotenv`, keeping secrets out of source code.


## 📸 Screenshots

### Successful Response
![Successful Output](images/output1.png)
![Successful Output](images/output2.png)

## 🛠️ Prerequisites

- Python 3.9+ 
- An API key for your chosen LLM provider (e.g., OpenAI).
- `pip` for installing dependencies.

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vaqarhasan/agentic-ai-learning-lab.git
   cd 080-langchain-dynamic-calls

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

Once running, your default browser will open at http://localhost:8501.

1. Type a prompt into the **Enter your prompt** field — for example:
   - `xnumadd 10 and 3`
   - `xnumsub 10 and 3`
   - `Run xnumadd on 25 and 7`
2. Optionally tick **Include seed few-shot messages** to prepend the sample conversation and compare how the agent behaves with vs. without seeding.
3. Click **Generate**.
4. The **Agent Response** section shows the raw agent result.
5. Expand **Debug: full message trace** to inspect the complete list of messages the agent processed.

## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.

## Project Structure

```text
080-langchain-dynamic-calls/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore file
├── .env.example        # Sample .env file
├── README.md           # Project documentation
└── images/
    ├── output1.png     # Screenshot: initial Streamlit UI with prompt input
    └── output2.png     # Screenshot: agent response and debug message trace  