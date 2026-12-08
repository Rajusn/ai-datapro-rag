# AI DataPro — Document Intelligence & RAG
A Streamlit prototype for extracting document text, indexing chunks with Hugging Face embeddings and FAISS, and generating grounded answers using a LangGraph retrieval/generation workflow and Groq.

## Run locally
Python 3.11 recommended. Install Tesseract separately for image OCR.
```sh
pip install -r requirements.txt
python -m streamlit run app.py
```
Enter your own Groq API key in the sidebar or set GROQ_API_KEY in your environment. Never commit keys.

## Deploy
Push these files to a GitHub repository. In Streamlit Community Cloud, create an app from the repository, branch main, entry point app.py. packages.txt installs Tesseract. Select Python 3.11 if available. Users supply their own Groq key. The embedding model downloads on first use.

## Architecture
Upload → extraction → overlapping chunks → MiniLM embeddings → FAISS → LangGraph retrieve → Groq generate → answer and retrieved evidence.

## Tests
`python -m pytest -q`

## Limitations
Prototype: no persistent storage, Supabase authentication or RLS yet. No legacy DOC support or scanned PDF OCR (image OCR supported). Summaries cover retrieved excerpts, not necessarily the entire document. Retrieved source labels are chunk identifiers, not verified citations. Retrieval and hallucination metrics not yet measured. Do not upload sensitive documents; retrieved excerpts are sent to Groq. No production security or load testing performed. Dependencies and live hosting need integration verification.
