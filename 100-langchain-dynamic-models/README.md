# LangChain Dynamic Models

A simple, lightweight Streamlit web application powered by LangChain that **dynamically routes prompts to different OpenAI models** based on the intent and complexity of the user's prompt. It also exposes a **temperature slider** and optional **few-shot seed messages** so you can experiment with model behavior in real time.

## 🚀 Features

- **Dynamic model routing** — keyword-based intent detection (`select_model`) sends beginner prompts to `gpt-4o-mini` and expert/architecture prompts to a higher-tier model.
- **User-controlled temperature** — a slider (0.0–2.0) lets you tune consistency vs. creativity, passed directly to `init_chat_model`.
- **Optional seed few-shot messages** — a checkbox that prepends example user/assistant turns to guide the agent's response style.
- **Debug trace** — an expander showing the full `result["messages"]` trace from the agent for inspection.
- **LangChain Agent** — uses `init_chat_model` and `create_agent` to generate responses.

## 📸 Screenshots

### Default UI — Prompt, Temperature Slider & Seed Toggle
![UI Overview](images/output1.png)

### Generated Response with Debug Trace
![Successful Output](images/output2.png)

## 🛠️ Prerequisites

- Python 3.9+
- An API key for your chosen LLM provider (e.g., OpenAI).
- `pip` for installing dependencies.

## 📦 Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/vaqarhasan/agentic-ai-learning-lab.git
   cd 100-langchain-dynamic-models/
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

   > **Note:** By default the app loads `C:/myenv/prod/.env` via `load_dotenv`. If you keep your `.env` in the project folder instead, update the path in `app.py` to `load_dotenv()` or `load_dotenv(".env")`.

5. **Run the Streamlit application:**

   ```bash
   streamlit run app.py
   ```

## Usage

1. Once running, your default browser will open at `http://localhost:8501`.
2. **Enter a prompt** in the text area (e.g., *"Explain simply what an API is for a beginner"* or *"Design a scalable production architecture for a chat service"*).
3. **Adjust the temperature** slider (0.0 = consistent, 1.0 = balanced, 2.0 = more varied).
4. **Optionally check** *"Include seed few-shot messages"* to prepend example turns and steer the response style.
5. Click **Generate Response** to see the routed model, the agent's answer, and expand the **Debug: full message trace** to inspect the full message list.

> **Routing tip:** The expert branch triggers when your prompt contains words like `expert`, `advanced`, `architecture`, `optimize`, `production`, or `scalable`. Anything else falls back to the default model.

## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.

## Project Structure

```text
100-langchain-dynamic-models/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore file
├── .env.example        # Sample .env file
├── README.md           # Project documentation
└── images/
    ├── output1.png     # Screenshot: UI with prompt, temperature slider & seed toggle
    └── output2.png     # Screenshot: Generated response & debug trace
```