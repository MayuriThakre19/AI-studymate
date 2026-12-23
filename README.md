# AI StudyMate

An AI web app where students upload their study PDFs, ask questions, understand tough topics, practise with quizzes and flashcards, and track which topics need more work. Answers come only from the uploaded PDF, with file name and page number as the source.

Built as part of the DevNest.code GenAI internship.

## Status

| Week | Scope | State |
| --- | --- | --- |
| 1 | Planning report, architecture, GitHub repo | Done |
| 2 | Environment setup, PDF upload page, text extraction | In progress |
| 3+ | Chunking, embeddings, ChromaDB, grounded Q&A, quizzes, progress tracking | Planned |

## Tech stack

Python, Streamlit, PyMuPDF, python-dotenv. Planned: sentence-transformers embeddings, ChromaDB, Google Gemini API, SQLite.

## Setup

1. Clone the repository

   ```bash
   git clone https://github.com/MayuriThakre19/AI-studymate.git
   cd AI-studymate
   ```

2. Create and activate a virtual environment

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install the dependencies

   ```bash
   pip install -r requirements.txt
   ```

4. Add your API key

   ```bash
   # Windows
   copy .env.example .env
   # macOS / Linux
   cp .env.example .env
   ```

   Open `.env` and replace `your_api_key_here` with your real key. The `.env` file is ignored by Git and must never be committed.

5. Run the app

   ```bash
   streamlit run app.py
   ```

   Open the link shown in the terminal (usually http://localhost:8501), upload a PDF and check the extracted text per page.

## Project structure

```text
app.py                  Streamlit entry point (upload page, text preview)
src/config.py           Loads settings from .env
src/ingestion/extract.py  PyMuPDF text extraction with page numbers
data/sample_pdfs/       Small test PDFs only
docs/                   Planning report and architecture diagram
.env.example            Variable names only, no real keys
requirements.txt        Python dependencies
```

## Security note

Never commit API keys. Keep them in `.env` only.
