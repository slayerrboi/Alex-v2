from io import BytesIO

from docx import Document
from PyPDF2 import PdfReader


def extract_text(filename: str, data: bytes) -> str:
    suffix = filename.lower().rsplit(".", 1)[-1]
    if suffix == "pdf":
        reader = PdfReader(BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    if suffix == "docx":
        doc = Document(BytesIO(data))
        return "\n".join(paragraph.text for paragraph in doc.paragraphs).strip()
    return data.decode("utf-8", errors="ignore")
