import os
import easyocr
import pymupdf

RAW_DIR = "data/raw"
OUTPUT_DIR = "data/extracted_text"

reader = easyocr.Reader(['en'], gpu=False)

def extract_text_from_image(image_path):
    results = reader.readtext(image_path, detail=0)
    return "\n".join(results)

def extract_text_from_pdf(pdf_path):
    text = ""
    doc = pymupdf.open(pdf_path)

    for page in doc:
        text += page.get_text()
    return text

if __name__ == "__main__":

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Loop through batch folders
    for batch_folder in os.listdir(RAW_DIR):
        batch_path = os.path.join(RAW_DIR, batch_folder)

        if not os.path.isdir(batch_path):
            continue

        print(f"\nProcessing {batch_folder}...")

        for file in os.listdir(batch_path):
            file_path = os.path.join(batch_path, file)

            if file.lower().endswith((".png", ".jpg", ".jpeg")):
                text = extract_text_from_image(file_path)

            elif file.lower().endswith(".pdf"):
                text = extract_text_from_pdf(file_path)

            else:
                continue

            # Save with batch prefix
            output_filename = f"{batch_folder}_{file}.txt"
            output_path = os.path.join(OUTPUT_DIR, output_filename)

            with open(output_path, "w", encoding="utf-8") as f:
                f.write(text)

            print(f"Saved: {output_filename}")

    print("\nAll batches processed successfully.")
