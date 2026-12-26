# 01 - OpenAI API Basics 🦄

This module covers connecting to the OpenAI API using the official Python SDK, securely managing API keys with `python-dotenv`, and generating text with `client.responses.create()`.

---

## 📸 Screenshot

![Jupyter Notebook Execution](./images/jupyter_screenshot.png)

---

## 🎯 What You Will Learn

- Installing and importing the `openai` SDK.
- Loading `OPENAI_API_KEY` from a `.env` file using `python-dotenv`.
- Initializing the `OpenAI` client.
- Calling `client.responses.create()`.
- Printing generated output with `response.output_text`.

---

## 📂 Folder Contents

```text
01-openai-api-basics/
├── vaqar_api_key_test.ipynb     # Main Jupyter Notebook
├── images/
│   └── jupyter_screenshot.png   # Screenshot of working output
└── README.md                    # Module documentation
```

---

## 🚀 How to Run

1. **Install dependencies:**
   ```bash
   pip install openai python-dotenv jupyterlab
   ```

2. **Create a `.env` file:**
   ```env
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

3. **Update the `.env` path in the notebook if needed:**
   ```python
   load_dotenv("C:/myenv/prod/.env")
   ```

4. **Launch JupyterLab and run the notebook:**
   ```bash
   jupyter lab vaqar_api_key_test.ipynb
   ```

---

## 💻 Code Walkthrough

```python
from openai import OpenAI
import os
from dotenv import load_dotenv

# 1. Load environment variables from the .env file
load_dotenv("C:/myenv/prod/.env")

# 2. Retrieve the API key and initialize the client
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

# 3. Generate a response
response = client.responses.create(
    model="gpt-5.4",
    input="Write a short bedtime story about a unicorn."
)

# 4. Print the output text
print(response.output_text)
```

### Sample Output
> Luna the unicorn lived in a silver meadow where the grass whispered in the moonlight. Every night, she walked softly among the flowers, her sparkling hooves making no sound at all.
>
> One evening, Luna found a tiny star resting in the clover. It had slipped from the sky and was too sleepy to shine. Gently, Luna lowered her head and let the little star rest on her glowing horn.
>
> “Don’t worry,” she whispered. “I’ll carry you home.”
>
> Through the quiet forest and up the misty hill, Luna trotted beneath the night sky. Fireflies blinked like lanterns to guide her way, and the owls hummed a soft, sleepy song.
>
> At the top of the hill, the clouds drifted low enough to touch. Luna stood tall, lifted her horn, and the little star gave one happy twinkle before floating back into the sky.
>
> Soon, all the stars shimmered brighter, as if thanking her.
>
> Luna curled up in the meadow once more, tucked beneath the gentle moon, and closed her eyes. Above her, the little star winked down all night long.
>
> And in the silver meadow, everything felt peaceful and safe.
>
> The end.

---

## 🔒 Security Note

- **Never commit your `.env` file** or share your `OPENAI_API_KEY` publicly.
- Ensure `.env` is listed in the root `.gitignore`.
- If a key is accidentally exposed, revoke it immediately in your OpenAI dashboard.
