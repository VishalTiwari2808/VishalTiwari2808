"""Text extraction helpers for pasted text and PDF resumes."""
from io import BytesIO
from pypdf import PdfReader

def extract_pdf_text(pdf_bytes: bytes) -> str:
    """Extract PDF text in memory without writing the uploaded file to disk."""
    if not pdf_bytes:
        raise ValueError("The uploaded PDF is empty.")
    try:
        reader = PdfReader(BytesIO(pdf_bytes), strict=False)
        if reader.is_encrypted:
            raise ValueError("This PDF is encrypted. Please upload an unlocked PDF.")
        text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
        if not text:
            raise ValueError(
                "No selectable text was found. Scanned/image-only PDFs need OCR, "
                "which is not included in this version."
            )
        return text
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("The PDF could not be read. Please check that it is valid.") from exc
