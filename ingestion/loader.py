import os
from pathlib import Path

def load_text_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def load_all_texts(folder: str):
    docs = []
    for file in Path(folder).glob("*.txt"):
        docs.append({"text": load_text_file(file), "source": str(file)})
    return docs
