import streamlit as st
from PyPDF2 import PdfReader
import random

st.set_page_config(page_title="AI Adaptive Learning Demo", layout="wide")

# ------------------------
# Session State
# ------------------------
if "level" not in st.session_state:
    st.session_state.level = "Easy"
if "score" not in st.session_state:
    st.session_state.score = 0
if "questions_done" not in st.session_state:
    st.session_state.questions_done = []

# ------------------------
# Title & Upload
# ------------------------
st.title("📚 AI-Powered Adaptive Learning App")
uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])

# ------------------------
# Mode Selection
# ------------------------
mode = st.radio("Choose Learning Mode:", ["Summary", "Quiz", "Adaptive Learning"])

if uploaded_file:
    pdf = PdfReader(uploaded_file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text()

    # ------------------------
    # Summary Mode
    # ------------------------
    if mode == "Summary":
        st.subheader("AI Generated Summary")
        st.write("...AI summary here...")  # Replace with AI summary code

    # ------------------------
    # Quiz Mode
    # ------------------------
    elif mode == "Quiz":
        st.subheader("Quiz Mode")
        # Example static questions
        questions = [
            {"q": "What is Adaptive Learning?", "options": ["A", "B", "C"], "ans": "A"},
            {"q": "AI generates questions?", "options": ["Yes", "No"], "ans": "Yes"}
        ]
        q = random.choice(questions)
        if q["q"] not in st.session_state.questions_done:
            st.write(q["q"])
            choice = st.radio("Select answer:", q["options"])
            if st.button("Submit"):
                if choice == q["ans"]:
                    st.success("Correct!")
                    st.session_state.score += 1
                else:
                    st.error(f"Wrong! Correct answer: {q['ans']}")
                st.session_state.questions_done.append(q["q"])

    # ------------------------
    # Adaptive Learning Mode
    # ------------------------
    elif mode == "Adaptive Learning":
        st.subheader("Adaptive Learning Mode")
        st.write(f"Current Level: {st.session_state.level}")
        st.write("AI generates questions based on your past mistakes.")
        # Here you would connect AI to generate similar questions dynamically
        st.write("...Adaptive AI Questions will appear here...")
