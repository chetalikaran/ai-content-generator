import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize client
client = Groq(api_key=GROQ_API_KEY)

# Page config
st.set_page_config(page_title="AI Content Generator", layout="centered")

# UI
st.title("AI Content Generator 🚀")
st.markdown("### Create viral content in seconds ✨")

# Inputs
business = st.text_input("Enter your business")

audience = st.selectbox(
    "Select your audience",
    ["Gen Z", "Premium", "Mass"]
)

goal = st.selectbox(
    "Select your goal",
    ["Engagement", "Sales", "Awareness"]
)

# Button
if st.button("Generate Content"):

    if business.strip() == "":
        st.warning("Please enter your business")
    else:
        prompt = f"""
        You are a social media expert.

        Create Instagram content for:
        Business: {business}
        Audience: {audience}
        Goal: {goal}

        Give:
        1. 5 viral reel ideas
        2. 3 engaging captions
        3. trending hashtags
        """

        with st.spinner("Generating... ⏳"):
           response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": prompt}
    ]
)
            

        result = response.choices[0].message.content

        st.success("Content Generated ✅")
        st.write(result)