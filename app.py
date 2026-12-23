"""AI StudyMate: Week 2 version.

Scope for this week: environment setup, PDF upload page and text extraction.
Question answering, quizzes and progress tracking come in later weeks.
"""

import streamlit as st

from src.config import get_api_key
from src.ingestion.extract import extract_pages

st.set_page_config(page_title="AI StudyMate", page_icon="📚", layout="wide")

st.title("📚 AI StudyMate")
st.caption("Upload your study PDFs. This week: upload and text extraction.")

# --- Sidebar: environment check (the key itself is never shown) ---
with st.sidebar:
    st.header("Setup check")
    if get_api_key():
        st.success("API key loaded from .env")
    else:
        st.error("API key missing. Copy .env.example to .env and add your key.")

# --- Upload ---
uploaded_files = st.file_uploader(
    "Upload one or more PDF files", type="pdf", accept_multiple_files=True
)

# Keep extracted pages for the next steps (chunking, embeddings) in later weeks.
if "documents" not in st.session_state:
    st.session_state["documents"] = {}

for uploaded in uploaded_files or []:
    try:
        pages = extract_pages(uploaded.getvalue(), uploaded.name)
    except ValueError as error:
        st.error(str(error))
        continue

    st.session_state["documents"][uploaded.name] = pages

    total_chars = sum(len(p.text) for p in pages)
    empty_pages = [p.page_number for p in pages if not p.text]

    st.subheader(uploaded.name)
    col1, col2, col3 = st.columns(3)
    col1.metric("Pages", len(pages))
    col2.metric("Characters extracted", f"{total_chars:,}")
    col3.metric("Pages with no text", len(empty_pages))

    if empty_pages:
        st.warning(
            "No text found on page(s) "
            + ", ".join(map(str, empty_pages))
            + ". These may be scanned images; OCR is out of scope for now."
        )

    page_number = st.number_input(
        "Preview page",
        min_value=1,
        max_value=len(pages),
        value=1,
        key=f"preview_{uploaded.name}",
    )
    preview = pages[page_number - 1]
    st.text_area(
        f"{preview.file_name}, page {preview.page_number}",
        preview.text or "(no text on this page)",
        height=300,
        key=f"text_{uploaded.name}_{page_number}",
    )
