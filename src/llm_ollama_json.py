import subprocess
import json
import os

PROMPT_FILE = "prompts/invoice_to_json.txt"
TEXT_DIR = "data/extracted_text"
OUTPUT_DIR = "data/output_json"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def extract_json_ollama(invoice_text):
    with open(PROMPT_FILE, "r", encoding="utf-8") as f:
        prompt = f.read().replace("{{INVOICE_TEXT}}", invoice_text)

    result = subprocess.run(
    ["ollama", "run", "llama3"],
    input=prompt,
    text=True,
    capture_output=True,
    encoding="utf-8",
    errors="ignore"
)

    return json.loads(result.stdout)


if __name__ == "__main__":
    files = os.listdir(TEXT_DIR)

    if not files:
        raise Exception(" No OCR files found")

    print(f" Processing {len(files)} invoices...\n")

    for file in files:
        if not file.endswith(".txt"):
            continue

        print(f" Processing invoice: {file}")

        with open(os.path.join(TEXT_DIR, file), "r", encoding="utf-8") as f:
            text = f.read()

        try:
            invoice_json = extract_json_ollama(text)

            output_file = file.replace(".txt", ".json")
            output_path = os.path.join(OUTPUT_DIR, output_file)

            with open(output_path, "w", encoding="utf-8") as jf:
                json.dump(invoice_json, jf, indent=2)

            print(f"Saved JSON → {output_file}\n")

        except Exception as e:
            print(f" Failed for {file}: {e}\n")

    print(" BULK INVOICE PROCESSING COMPLETED")
