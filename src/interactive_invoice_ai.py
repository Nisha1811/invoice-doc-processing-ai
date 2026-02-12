
import os
import subprocess

TEXT_DIR = "data/extracted_text"
SCHEMA_DIR = "schema_json"

# Default schema (fallback)
DEFAULT_SCHEMA = """
{
  "invoice_id": "",
  "invoice_date": "",
  "customer": "",
  "subtotal": 0,
  "tax": 0,
  "total": 0,
  "status": ""
}
"""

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

    print("\nInvoice loaded successfully.\n")
    print("Available Schemas:")
    print("- minimal")
    print("- detailed")
    print("Press ENTER to use default schema.")
    print("Type 'exit' to quit.\n")

    while True:
        schema_name = input("Enter schema name > ").strip()

        if schema_name.lower() == "exit":
            break

        # If Enter pressed → use default
        if schema_name == "":
            print("\nUsing default schema...\n")
            user_schema = DEFAULT_SCHEMA

        else:
            schema_file = os.path.join(SCHEMA_DIR, f"{schema_name}_schema.json")

            if os.path.exists(schema_file):
                with open(schema_file, "r", encoding="utf-8") as sf:
                    user_schema = sf.read()
                print(f"\nUsing {schema_name} schema...\n")
            else:
                print("Schema not found. Using default schema.\n")
                user_schema = DEFAULT_SCHEMA

        final_prompt = f"""
You are an intelligent invoice extraction system.

INVOICE TEXT:
{invoice_text}

USER REQUIRED JSON FORMAT:
{user_schema}

RULES:
- Return strictly valid JSON only
- Do NOT add explanations
- Do NOT add extra fields
- If any field is missing, use null
"""

        answer = ask_ollama(final_prompt)

        print("\nExtracted JSON:\n")
        print(answer)
        print("\n" + "-"*50 + "\n")
