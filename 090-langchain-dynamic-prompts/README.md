# LangChain Dynamic Prompts Demo

A simple, lightweight Streamlit web application powered by LangChain that demonstrates **dynamic, role-based prompt generation** using middleware and runtime context. Instead of relying on a single static system prompt, this app dynamically injects instructions into the prompt before calling the LLM based on the user's selected role (`beginner` or `expert`). It also supports optional seed few-shot messages and includes a built-in debug trace expander to inspect the full message history passed to the agent.

## 🚀 Features

- **Dynamic Role-Based Prompting:** Uses LangChain's `@dynamic_prompt` middleware (`role_based_prompt`) and a dataclass `Context` schema to tailor the system prompt dynamically at runtime.
  - **Beginner mode:** Explains concepts in simple language, uses analogies, and avoids heavy technical jargon.
  - **Expert mode:** Provides detailed technical explanations with advanced concepts, mathematical notation, and deeper architectural breakdowns.
- **Interactive Streamlit UI:** Clean and responsive interface with a text input for queries, a role selector dropdown (`beginner` / `expert`), and a **Generate** button.
- **Optional Seed Few-Shot Messages:** Toggle `Include seed few-shot messages` to prepend seed user/assistant example messages into the conversation context before your query.
- **Full Message Trace Debugging:** Includes an expander (`Debug: full message trace`) that displays the complete `result["messages"]` trace so you can inspect how the context and few-shot messages were assembled.
- **Environment-Driven Configuration:** Supports `.env` configuration for the LLM provider API key (`OPENAI_API_KEY`) and model name (`MODEL_NAME`).


## 📸 Screenshots

### Beginner Role Response
![Beginner Output](images/output1.png)

### Expert Role Response
![Expert Output](images/output2.png)

## 🛠️ Prerequisites

- Python 3.9+ 
- An API key for your chosen LLM provider (e.g., OpenAI).
- `pip` for installing dependencies.

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vaqarhasan/agentic-ai-learning-lab.git
   cd 090-langchain-dynamic-prompts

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

1. Once running, your default browser will open at http://localhost:8501.
2. Enter a query in the Enter your query input box (e.g., "Explain how quantum computing works" or "Explain recursion in programming").
3. Select a User Role from the dropdown (beginner or expert).
4. Optionally check Include seed few-shot messages to prepend seed examples to the conversation.
5. Click Generate to run the agent and view the role-specific response.



## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.

## Project Structure

```text
090-langchain-dynamic-prompts/
├── streamlit-langchain-llm-chat.py  # Main Streamlit application (or app.py)
├── requirements.txt                 # Python dependencies
├── .gitignore                       # Git ignore file
├── .env.example                     # Sample .env file
├── README.md                        # Project documentation
└── images/
    ├── output1.png                  # Screenshot: beginner role response
    └── output2.png                  # Screenshot: expert role response