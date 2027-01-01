# LangChain Agent Memory Demo

A simple, lightweight Streamlit web application powered by LangChain's `create_agent` that demonstrates a tool-calling agent with in-memory conversation history (`InMemorySaver`), optional few-shot seed messages, and a full message trace debug view.

## 🚀 Features

- **Tool-calling agent** — Uses custom `@tool` functions (`xnumadd`, `xnumsub`, `xhello`, `xthanks`) with `create_agent`.
- **In-memory conversation memory** — Persists multi-turn state per `thread_id` using LangGraph's `InMemorySaver`.
- **Seed few-shot messages toggle** — Checkbox to inject seed `HumanMessage` / `AIMessage` examples into each request.
- **Debug message trace** — Expandable view showing the full `result["messages"]` returned by the agent.
- **Streamlit UI** — Clean input box and send button with cached agent resource (`@st.cache_resource`) to preserve memory across reruns.

## 📸 Screenshots

### Math Tools (Sum and Difference)
![Agent calculating sum and difference of 10 and 5](images/output1.png)
*The agent invokes the `xnumadd` and `xnumsub` tools to calculate both the sum and difference of two numbers.*

### Greeting and Thanking Tools
![Agent greeting and thanking Vaqar using xhello and xthanks tools](images/output2.png)
*With seed messages unchecked, the agent invokes the `xhello` and `xthanks` tools after the user introduces themselves.*

### Unsupported Query / Fallback Response
![Agent responding that it does not know how to check weather](images/output3.png)
*With seed messages enabled, asking about something outside the available tools (weather) triggers the fallback response.*

### Debug: Full Message Trace
![Expanded debug trace showing human, tool, and AI messages](images/output4.png)
*Expanding the debug expander reveals the underlying message trace, including tool calls and tool outputs.*

## 🛠️ Prerequisites

- Python 3.9+ 
- An API key for your chosen LLM provider (e.g., OpenAI).
- `pip` for installing dependencies.

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vaqarhasan/agentic-ai-learning-lab.git
   cd 070-langchain-memory-agent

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
   streamlit run streamlit-langchain-llm-chat.py
   ```

## Usage

Once running, your default browser will open at `http://localhost:8501`.

1. **(Optional) Check "Include seed few-shot messages"** to prepend the seed `HumanMessage` and `AIMessage` pair to the request.
2. **Enter a prompt** in the "You:" text box and click **Send**.
   - Try math: `a=10,b=5`
   - Try greetings/thanks: `My Name is Vaqar`
   - Try unsupported queries: `What is the weather in Toronto?` (should trigger the fallback response)
3. **Expand "Debug: full message trace"** to inspect the full `result["messages"]` list returned by the agent, including tool calls and outputs.


## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.

## Project Structure

```text
070-langchain-memory-agent/
├── streamlit-langchain-llm-chat.py         # Main Streamlit application
├── requirements.txt                        # Python dependencies
├── .gitignore                              # Git ignore file
├── .env.example                            # Sample .env file
├── README.md                               # Project documentation
└── images/
    ├── output1.png                         # Screenshot: Math tools (sum & difference) 
    ├── output2.png                         # Screenshot: Greeting & thanking tool calls
    ├── output3.png                         # Screenshot: Fallback response for unsupported query
    └── output4.png                         # Screenshot: Debug full message trace