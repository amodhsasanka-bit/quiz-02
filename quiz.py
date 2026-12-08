import streamlit as st

st.title("Welcome to the quiz!")

questions = [
    {"q": "What is 2 + 2?", "options": ["3", "4", "5"], "answer": "4"},
    {"q": "What is the capital of France?", "options": ["Paris", "Rome", "Madrid"], "answer": "Paris"},
    {"q": "Which planet is closest to the Sun?", "options": ["Venus", "Mercury", "Mars"], "answer": "Mercury"},
]

answers = []
for i, item in enumerate(questions):
    answers.append(st.radio(item["q"], item["options"], index=None, key=f"q{i}"))

if st.button("Submit"):
    score = sum(a == item["answer"] for a, item in zip(answers, questions))
    st.success(f"Your score: {score}/{len(questions)}")
