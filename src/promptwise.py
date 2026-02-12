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

if __name__ == "__main__":
    files = [f for f in os.listdir(TEXT_DIR) if f.endswith(".txt")]

    if not files:
        raise Exception("No invoice OCR files found")

    print("\nAvailable invoices:\n")
    for i, f in enumerate(files, start=1):
        print(f"{i}. {f}")

    choice = int(input("\nSelect invoice number: ")) - 1
    selected_file = files[choice]

    with open(os.path.join(TEXT_DIR, selected_file), "r", encoding="utf-8") as f:
        invoice_text = f.read()

    print("\nInvoice loaded. Ask anything about it.\n")
    print("Type 'exit' to quit.\n")

    while True:
        user_prompt = input(" Your prompt > ").strip()
        if user_prompt.lower() == "exit":
            break

        # normalize one-word prompts
        if len(user_prompt.split()) == 1:
            user_prompt = f"What is the {user_prompt}?"

        final_prompt = f"""
You are an invoice analysis assistant.

INVOICE TEXT:
{invoice_text}

USER QUESTION:
{user_prompt}

RULES:
- Answer ONLY what is asked
- If the question asks for a single field, return ONLY its value
- Do NOT add explanations
- Do NOT add extra details
- If the value is not found, reply exactly: Not found
"""

        answer = ask_ollama(final_prompt)
        print("\n Answer:\n", answer, "\n")