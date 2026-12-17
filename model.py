import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# API connection
client = genai.Client(api_key=api_key)

st.title("AI Writing Assistant")

# Model selection


# Task selection
task = st.selectbox(
    "Choose Task",
    ["Blog", "Email", "Code Explanation", "Social Media"]
)

# User content
content = st.text_area("Enter your content")

# Temperature
temperature = st.slider(
    "Temperature", 0.0, 2.0, 0.7
)

# Generate
if st.button("Generate"):

    if content.strip() == "":
        st.warning("Enter some content first")

    else:

        if task == "Blog":
            prompt = "Write a blog about " + content

        elif task == "Email":
            prompt = "Draft an email about " + content

        elif task == "Code Explanation":
            prompt = "Explain this code simply: " + content

        else:
            prompt = "Create a social media post about " + content

        try:
            with st.spinner("Generating..."):

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt,
                    config={
                        "temperature": temperature
                    }
                )

            st.subheader("Generated Output")
            st.markdown(response.text)

        except Exception as e:
            st.error(f"Error: {e}")
