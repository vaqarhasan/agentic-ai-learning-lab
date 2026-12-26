# 01 - OpenAI API Basics 🦄

This module covers the fundamentals of connecting to the OpenAI API using the official Python SDK, securely managing API keys with `python-dotenv`, and generating text using the modern `responses.create()` endpoint.

---

## 📸 Screenshot

![Jupyter Notebook Execution](./images/jupyter_screenshot.png)

---

## 🎯 What You Will Learn

- Setting up the official `openai` Python SDK.
- Loading sensitive API keys from a `.env` file using `python-dotenv` instead of hardcoding them.
- Initializing the `OpenAI` client.
- Calling `client.responses.create()` to generate a completion.
- Extracting and printing the generated text via `response.output_text`.

---

## 📂 Folder Contents

```text
01-openai-api-basics/
├── vaqar_api_key_test.ipynb     # Main Jupyter Notebook
├── images/
│   └── jupyter_screenshot.png   # Screenshot of working output
└── README.md                    # Module documentation (this file)
