import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load env variables
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Load model
model = genai.GenerativeModel("gemini-2.5-flash-lite")

# Page settings
st.set_page_config(page_title="NCERT Exam Notes AI", page_icon="📚")

# Sidebar
with st.sidebar:
    st.header("About")
    st.write(
        "AI assistant for students (Class 1–12) to generate "
        "exam-ready notes based on NCERT topics."
    )

    st.header("Subjects")
    st.write("📘 Science")
    st.write("📗 Mathematics")
    st.write("📙 Social Science")
    st.write("📓 History")
    st.write("📔 Geography")
    st.write("📒 Civics")

# Title
st.title("📚 NCERT Exam Notes AI")
st.caption("Quick answers for exam preparation")

# Example questions
st.subheader("Example Questions")
st.write("• What is photosynthesis?")
st.write("• Causes of climate change")
st.write("• Pythagoras theorem")
st.write("• What is democracy?")

# Answer format selector
answer_type = st.selectbox(
    "Select Answer Type",
    ["Short Notes", "2 Marks Answer", "5 Marks Answer"]
)

# Question input
user_input = st.text_input("Ask your question")

if user_input:

    # Prompt logic based on answer type
    if answer_type == "Short Notes":
        instruction = """
Give SHORT revision notes.
• Use bullet points
• Maximum 4 points
• Each point one short sentence
"""

    elif answer_type == "2 Marks Answer":
        instruction = """
Give a 2-mark exam answer.
• 2–3 concise sentences
• Simple explanation
"""

    else:
        instruction = """
Give a 5-mark exam answer.
• 5–6 sentences
• Clear explanation
• Include key points
"""

    prompt = f"""
You are an AI tutor helping students from Class 1 to Class 12
prepare for exams using NCERT concepts.

{instruction}

Use simple language suitable for school students. and only tell study related things.

Question:
{user_input}
"""

    response = model.generate_content(
        prompt,
        generation_config={
            "max_output_tokens": 150,
            "temperature": 0.2
        }
    )

    st.write("### 📌 Answer")
    st.markdown(response.text)