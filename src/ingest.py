import os
from pypdf import PdfReader

DOCS_DIR = "data/docs"

def read_txt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def read_pdf(path):
    reader = PdfReader(path)
    text = []

    for page in reader.pages:
        text.append(page.extract_text() or "")

    return "\n".join(text)


def load_docs(folder=DOCS_DIR):
    if not os.path.exists(folder):
        raise FileNotFoundError(f"Missing folder: {folder}")

    all_text = []

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if file.endswith(".txt"):
            all_text.append(read_txt(path))

        elif file.endswith(".pdf"):
            all_text.append(read_pdf(path))

    return "\n\n".join(all_text)