import os
import json
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

PROMPT_FILE = "prompts/invoice_to_json.txt"
TEXT_DIR = "data/extracted_text"

def extract_json_openai(invoice_text):
    with open(PROMPT_FILE, "r", encoding="utf-8") as f:
        prompt = f.read().replace("{{INVOICE_TEXT}}", invoice_text)

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are an invoice extraction system."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return json.loads(response.choices[0].message.content)

if __name__ == "__main__":
    files = [f for f in os.listdir(TEXT_DIR) if f.endswith(".txt")]

    if not files:
        raise Exception("No OCR text files found")

    test_file = files[0]
    print(f" Processing invoice: {test_file}")

    with open(os.path.join(TEXT_DIR, test_file), "r", encoding="utf-8") as f:
        invoice_text = f.read()

    result = extract_json_openai(invoice_text)

    print("\n OpenAI JSON Output:\n")
    print(json.dumps(result, indent=2))

