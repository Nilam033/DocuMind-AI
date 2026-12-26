# DocuMind AI — Chatbot Analisis Dokumen (RAG)

Aplikasi Chatbot Analisis Dokumen berbasis **Retrieval-Augmented Generation (RAG)** yang memungkinkan pengguna mengunggah dokumen **PDF, DOCX, atau TXT**, lalu mengajukan pertanyaan dan mendapatkan jawaban akurat lengkap dengan referensi sumbernya.

## Teknologi yang Digunakan
- **Backend:** Python, FastAPI, ChromaDB (Vector Database)
- **AI & Embedding:** Gemini Embedding 2 (dimensi 768), Gemini 3.5 Flash Lite (LLM)
- **Frontend:** Streamlit, Requests
- **Parameter RAG:** Chunk size `800` karakter, overlap `120` karakter, Top-K retrieval `3`

## Struktur Proyek
```text
DocuMind AI/
├── .streamlit/
│   └── config.toml
├── backend/
│   └── app/
│       ├── main.py
│       ├── routes/
│       │   ├── chat_routes.py
│       │   └── document_routes.py
│       └── services/
│           ├── document_processor.py
│           ├── embedding_service.py
│           ├── rag_service.py
│           ├── text_chunker.py
│           └── vector_store.py
├── frontend/
│   ├── app.py
│   ├── style.css
│   ├── components/
│   │   ├── chat_interface.py
│   │   ├── document_upload.py
│   │   └── sidebar.py
│   └── services/
│       └── api_client.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

> Catatan: Folder `chroma_db/`, `data/uploads/`, dan file `.env` tidak disertakan di repositori (diabaikan melalui `.gitignore`).

## Cara Menjalankan Aplikasi

1. **Clone repositori & masuk ke folder proyek:**
   ```bash
   git clone https://github.com/Nilam033/DocuMind-AI.git
   cd "DocuMind AI"
   ```

2. **Instal dependensi:**
   ```bash
   pip install -r requirements.txt
   pip install streamlit requests
   ```

3. **Konfigurasi API Key:**
   Salin file `.env.example` menjadi `.env`, lalu masukkan API Key Google Gemini yang valid.

4. **Jalankan Backend (Terminal 1):**
   ```bash
   uvicorn backend.app.main:app --reload
   ```
   Dokumentasi Swagger UI dapat diakses di `[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)`.

5. **Jalankan Frontend (Terminal 2):**
   ```bash
   streamlit run frontend/app.py
   ```
   Aplikasi dapat diakses di `http://localhost:8501`.

## Tim Pengembang (Kelompok 5 — Sistem Informasi B)
- **Mutiara Rezki Amalia** (60900124040) — Backend & AI (FastAPI, Ekstraksi, Chunking, Embedding, ChromaDB, LLM & RAG)
- **Nilam Cika Aryanti** (60900124033) — Frontend & Integrasi (UI Streamlit, Upload Dokumen, Chat, Integrasi API, Uji & Dokumentasi)