# AI Image & Text Generator Router

A simple, lightweight Streamlit web application that dynamically routes user prompts to the right OpenAI model — basic text, advanced reasoning, or image generation — based on keyword analysis.

## 🚀 Features
- **Dynamic Model Routing:** Automatically inspects the prompt and selects the appropriate model (`BASIC`, `ADVANCED`, or `IMAGE`).
- **Image Generation:** Generates 1024x1024 images directly in the UI using OpenAI's image model.
- **Few-Shot Seed Toggle:** Optional checkbox to include seed few-shot messages for text routes.
- **Debug Trace:** Expandable debug panel showing the full message trace sent to the text models.
- **Clean Streamlit UI:** Simple prompt box, route indicator, and inline image/response rendering.

## 📸 Screenshots
![Prompt input and Generate button](images/output1.png)
![Generated image output](images/output2.png)

## 🛠️ Prerequisites
- Python 3.9+
- An API key for your chosen LLM provider (e.g., OpenAI).
- `pip` for installing dependencies.

## 📦 Installation
1. **Clone the repository:**

   ```bash
   git clone https://github.com/vaqarhasan/agentic-ai-learning-lab.git
   cd 105-ai-image-generator-router/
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
2. Enter a prompt in the "Enter your Prompt" text area.
3. (Optional) Check "Include seed few-shot messages" to prepend seed messages for text routes.
4. Click Generate.
5. The app will display the Selected Route (BASIC, ADVANCED, or IMAGE) and then render either the text response or the generated image.
6. For text routes, expand "Debug: full message trace" to inspect the exact messages sent to the model2. 

## 🔒 Security Note
- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.

## Project Structure
```text
105-ai-image-generator-router/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore file
├── .env.example        # Sample .env file
├── README.md           # Project documentation
└── images/
    ├── output1.png     # Screenshot: UI with prompt, temperature slider & seed toggle
    └── output2.png     # Screenshot: Generated response & debug trace
```