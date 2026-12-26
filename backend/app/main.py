from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.routes.document_routes import router as document_router
from backend.app.routes.chat_routes import router as chat_router


app = FastAPI(
    title="DocuMind AI API",
    description="Backend API untuk aplikasi analisis dokumen berbasis AI",
    version="1.0.0"
)

# Mengizinkan komunikasi dengan frontend Streamlit
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DocuMind AI API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "DocuMind AI"
    }


# Mendaftarkan endpoint dokumen
app.include_router(document_router)
app.include_router(chat_router)