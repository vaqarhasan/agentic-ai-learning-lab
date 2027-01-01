# LangChain Agent Memory Demo

A simple, lightweight Streamlit web application powered by LangChain's .......

## 🚀 Features

- **
- **

## 📸 Screenshots

### Successful Response
![Successful Output](images/output1.png)
![Successful Output](images/output2.png)
![Successful Output](images/output3.png)
![Successful Output](images/output4.png)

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
    └── output1.png                          # App preview screenshot  
    └── output2.png                          # App preview screenshot  
    └── output3.png                          # App preview screenshot  
    └── output4.png                          # App preview screenshot  