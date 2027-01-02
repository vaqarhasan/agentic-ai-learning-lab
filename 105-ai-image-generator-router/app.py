"""
Author: Vaqar Hasan
"""

# Dynamic Model Routing with OpenAI API
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import base64

# Load environment variables
load_dotenv("C:/myenv/prod/.env")

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("Dynamic Model Routing - Vaqar")

user_prompt = st.text_area("Enter your Prompt")

# NEW: checkbox for few-shot seed messages
include_seed = st.checkbox("Include seed few-shot messages", value=False)


# -------------------------
# MODEL ROUTER
# -------------------------
def select_model(prompt: str) -> str:

    text = prompt.lower()

    image_keywords = [
        "create",
        "generate",
        "image",
        "picture",
        "photo",
        "draw",
        "illustration"
    ]

    expert_keywords = [
        "expert",
        "advanced",
        "architecture",
        "optimize",
        "production",
        "scalable"
    ]

    # Image request
    if any(word in text for word in image_keywords):
        return "IMAGE"

    # Advanced request
    elif any(word in text for word in expert_keywords):
        return "ADVANCED"

    # Normal/simple request
    else:
        return "BASIC"


# -------------------------
# BUILD MESSAGES (with optional seed)
# -------------------------
def build_messages(prompt: str, include_seed: bool):
    messages = []

    if include_seed:
        messages.append({
            "role": "system",
            "content": "You are a helpful assistant."
        })
        messages.append({
            "role": "user",
            "content": "Example seed prompt"
        })
        messages.append({
            "role": "assistant",
            "content": "Example seed response"
        })

    messages.append({
        "role": "user",
        "content": prompt
    })

    return messages


# -------------------------
# GENERATE BUTTON
# -------------------------
if st.button("Generate"):

    if user_prompt:

        route = select_model(user_prompt)

        st.write("### Selected Route")
        st.write(route)

        # BASIC TEXT MODEL
        if route == "BASIC":

            messages = build_messages(user_prompt, include_seed)

            result = client.responses.create(
                model="gpt-4o-mini",
                input=messages
            )

            st.write("### Response")
            st.write(result.output_text)

            # NEW: debug trace
            with st.expander("Debug: full message trace"):
                st.write(messages)

        # ADVANCED TEXT MODEL
        elif route == "ADVANCED":

            messages = build_messages(user_prompt, include_seed)

            result = client.responses.create(
                model="gpt-5.4",
                input=messages
            )

            st.write("### Response")
            st.write(result.output_text)

            # NEW: debug trace
            with st.expander("Debug: full message trace"):
                st.write(messages)

        # IMAGE GENERATION MODEL
        elif route == "IMAGE":

            result = client.images.generate(
                model="gpt-image-2.5-sunburst",
                prompt=user_prompt,
                size="1024x1024"
            )

            image_base64 = result.data[0].b64_json
            image_bytes = base64.b64decode(image_base64)

            st.write("### Generated Image")
            st.image(image_bytes)

            # NEW: debug trace (image route has no messages, so show a note)
            with st.expander("Debug: full message trace"):
                st.write("Image route does not use messages; prompt sent was:")
                st.write(user_prompt)