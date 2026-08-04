from io import BytesIO
from pypdf import PdfReader


class DocumentService:
    @staticmethod
    def read_pdf(data: bytes) -> str:
        reader = PdfReader(BytesIO(data))
        return '\n'.join(page.extract_text() or '' for page in reader.pages)[:12000]

    @staticmethod
    def read_text(data: bytes) -> str:
        return data.decode('utf-8', errors='ignore')[:12000]
