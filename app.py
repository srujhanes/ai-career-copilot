import os
from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

# Load API key
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

st.title("🤖 AI Career Agent")
st.subheader("Smart AI that plans your career step-by-step")

role = st.text_input("Enter your career goal:")

if st.button("Run Agent"):
    if role:

        # Agent-style prompt
        prompt = f"""
You are an intelligent career planning agent.

Your job is to:
1. Understand the role: {role}
2. Break down required skills
3. Identify beginner → advanced roadmap
4. Suggest 3 real-world projects
5. Suggest learning resources

Respond clearly with sections:
- Skills
- Roadmap
- Projects
- Resources
"""

        with st.spinner("Agent is thinking... 🤖"):
            response = client.chat.completions.create(
                model="openai/gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )

        st.success("Agent Response Ready ✅")
        st.write(response.choices[0].message.content)

    else:
        st.warning("Please enter a role.")