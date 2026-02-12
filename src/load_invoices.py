import os
from PIL import Image
import pymupdf as fitz


IMAGE_DIR = "data/raw/images"
PDF_DIR = "data/raw/pdfs"

def load_images():
    images = []
    for file in os.listdir(IMAGE_DIR):
        if file.lower().endswith((".png", ".jpg", ".jpeg")):
            path = os.path.join(IMAGE_DIR, file)
            img = Image.open(path)
            images.append((file, img))
    return images

def load_pdfs():
    pdfs = []
    for file in os.listdir(PDF_DIR):
        if file.lower().endswith(".pdf"):
            path = os.path.join(PDF_DIR, file)
            pdf = fitz.open(path)
            pdfs.append((file, pdf))
    return pdfs

if __name__ == "__main__":
    images = load_images()
    pdfs = load_pdfs()

    print(f" Images loaded: {len(images)}")
    print(f" PDFs loaded: {len(pdfs)}")

    for name, img in images:
        print(f"Image: {name} | Size: {img.size}")

    for name, pdf in pdfs:
        print(f" PDF: {name} | Pages: {len(pdf)}")
