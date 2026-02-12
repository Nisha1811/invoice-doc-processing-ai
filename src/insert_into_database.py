import os
import json
import sqlite3

DB_PATH = "invoice_database.db"
JSON_DIR = "data/output_json"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

files = [f for f in os.listdir(JSON_DIR) if f.endswith(".json")]

print(f"\nInserting {len(files)} invoices into database...\n")

for file in files:
    file_path = os.path.join(JSON_DIR, file)

    with open(file_path, "r", encoding="utf-8") as f:
        json_data = json.load(f)

    batch_id = file.split("_")[0]

    cursor.execute("""
        INSERT INTO invoices (invoice_name, batch_id, json_data)
        VALUES (?, ?, ?)
    """, (file, batch_id, json.dumps(json_data)))

    print(f"Inserted: {file}")

conn.commit()
conn.close()

print("\nAll invoices inserted successfully.")
