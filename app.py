import streamlit as st
import os
import subprocess

TEXT_DIR = "data/extracted_text"

def ask_ollama(prompt):
    result = subprocess.run(
        ["ollama", "run", "llama3"],
        input=prompt,
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="ignore"
    )
    return result.stdout.strip()


st.title(" AI Invoice Analysis Assistant")

# Load invoice files
files = [f for f in os.listdir(TEXT_DIR) if f.endswith(".txt")]

if not files:
    st.error("No invoice OCR files found.")
    st.stop()

selected_file = st.selectbox("Select Invoice", files)

# Load invoice text
with open(os.path.join(TEXT_DIR, selected_file), "r", encoding="utf-8") as f:
    invoice_text = f.read()

user_question = st.text_input("Ask a question about this invoice:")

if st.button("Get Answer"):

    if user_question:

        if len(user_question.split()) == 1:
            user_question = f"What is the {user_question}?"

        final_prompt = f"""
You are an invoice analysis assistant.

INVOICE TEXT:
{invoice_text}

USER QUESTION:
{user_question}

Rules:
- Answer ONLY what is asked
- If single field → return only value
- Do NOT add explanations
- If not found → reply exactly: Not found
"""

        with st.spinner("Thinking..."):
            answer = ask_ollama(final_prompt)

        st.success("Answer:")
        st.write(answer)

    else:
        st.warning("Please enter a question.")
