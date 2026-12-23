"""Step 1 of the pipeline: extract text from a PDF, page by page.

Page numbers are kept with the text because source-backed answers later
need to show the exact file name and page number.
"""

from dataclasses import dataclass

import fitz  # PyMuPDF


@dataclass
class PageText:
    file_name: str
    page_number: int  # starts at 1, same as the page number a student sees
    text: str


def extract_pages(pdf_bytes: bytes, file_name: str) -> list[PageText]:
    """Return one PageText per page of the PDF.

    Raises ValueError if the PDF is password protected or cannot be read.
    """
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    except Exception as error:
        raise ValueError(f"Could not read '{file_name}': {error}") from error

    with doc:
        if doc.needs_pass:
            raise ValueError(f"'{file_name}' is password protected.")
        pages = []
        for page_number, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()
            pages.append(PageText(file_name, page_number, text))
    return pages
