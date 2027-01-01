#####
"""
Author: Abhishek S
"""
####

# Dynamic Model Routing with OpenAI API
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import base64
 
# Load environment variables
load_dotenv()
 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
 
st.title("Dynamic Model Routing")
 
user_prompt = st.text_area("Enter your Prompt")
 
 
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
# GENERATE BUTTON
# -------------------------
if st.button("Generate"):
 
    if user_prompt:
 
        route = select_model(user_prompt)
 
        st.write("### Selected Route")
        st.write(route)
 
        # BASIC TEXT MODEL
        if route == "BASIC":
 
            response = client.responses.create(
                model="gpt-4o-mini",
                input=user_prompt
            )
 
            st.write("### Response")
            st.write(response.output_text)
 
 
        # ADVANCED TEXT MODEL
        elif route == "ADVANCED":
 
            response = client.responses.create(
                model="gpt-5.4",
                input=user_prompt
            )
 
            st.write("### Response")
            st.write(response.output_text)
 
 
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
           