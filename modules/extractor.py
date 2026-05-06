"""
PDF text extraction using PyMuPDF (fitz).
"""
import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_file) -> str:
    """
    Extracts all text from a PDF file object or path.

    Args:
        pdf_file: A file-like object (bytes) or a file path string.

    Returns:
        str: The full extracted text.
    """
    try:
        if hasattr(pdf_file, "read"):
            pdf_bytes = pdf_file.read()
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        else:
            doc = fitz.open(pdf_file)

        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text.strip()
    except Exception as e:
        return f"[Error extracting text: {e}]"


def extract_metadata(pdf_file) -> dict:
    """
    Extracts document metadata (title, author, etc.) from a PDF.

    Returns:
        dict: Metadata dictionary.
    """
    try:
        if hasattr(pdf_file, "read"):
            pdf_bytes = pdf_file.read()
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        else:
            doc = fitz.open(pdf_file)

        meta = doc.metadata
        doc.close()
        return meta
    except Exception as e:
        return {"error": str(e)}
