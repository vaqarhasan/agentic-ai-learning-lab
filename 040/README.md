# LLMs Generator - Chat Without Agents

A simple, lightweight Streamlit web application powered by LangChain's `create_agent` (used here as a direct LLM wrapper without custom tooling/agents) to generate responses from Large Language Models (LLMs).

## 🚀 Features

- **Simple & Clean UI:** Built with Streamlit for rapid interaction.
- **Environment Driven:** Easily configure API keys and model names via a `.env` file.
- **Flexible Model Support:** Uses LangChain's provider-prefixed model strings (e.g., `openai:gpt-4o-mini`).
- **Error Handling:** Displays graceful error messages in the UI if the model fails or the prompt is empty.
- **Structured Output:** Directly extracts content blocks from the response messages.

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
   cd 30-langchain_basics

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

Once running, your default browser will open at `http://localhost:8501`. Enter a prompt (e.g., *"Which city is the capital of Canada"*) and click **Generate** to see the LLM's response.

## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.

## Project Structure

```text
cd 03-langchain_basics/
├── streamlit-langchain-llm-chat.py         # Main Streamlit application
├── requirements.txt                        # Python dependencies
├── .gitignore                              # Git ignore file
├── .env.example                            # Sample .env file
├── README.md                               # Project documentation
└── images/
    └── output.png                          # App preview screenshot  