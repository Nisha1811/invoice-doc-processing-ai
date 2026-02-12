import sqlite3
import json
import subprocess

DB_PATH = "invoice_database.db"

def ask_llama(prompt):
    result = subprocess.run(
        ["ollama", "run", "llama3"],
        input=prompt,
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="ignore"
    )
    return result.stdout.strip()


def load_all_invoices():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT invoice_name, batch_id, json_data FROM invoices")
    rows = cursor.fetchall()

    conn.close()

    invoices = []

    for name, batch, json_text in rows:
        try:
            data = json.loads(json_text)
            data["invoice_name"] = name
            data["batch_id"] = batch
            invoices.append(data)
        except:
            continue

    return invoices


if __name__ == "__main__":

    invoices = load_all_invoices()
    print(f"\nLoaded {len(invoices)} invoices from all batches.\n")

    print("AI Global Invoice Query Engine Ready.")
    print("Ask anything about any invoice or batch.")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("Ask your question > ")

        if question.lower() == "exit":
            break

        # Prepare structured data for LLM
        invoices_json = json.dumps(invoices[:20], indent=2)

        final_prompt = f"""
You are an intelligent invoice reasoning engine.

You are given invoice data from multiple batches.

INVOICE DATABASE:
{invoices_json}

USER QUESTION:
{question}

RULES:
- Answer clearly and precisely
- Use only the provided invoice data
- Perform calculations if required
- If not found, say "Data not available"
"""

        answer = ask_llama(final_prompt)

        print("\nAnswer:")
        print(answer)
        print("\n" + "-"*50 + "\n")
