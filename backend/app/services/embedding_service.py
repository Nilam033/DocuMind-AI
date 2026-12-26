import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Membaca API Key dari file .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY tidak ditemukan di .env")


# Membuat koneksi ke Gemini
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-embedding-2"
EMBEDDING_DIMENSION = 768


def embed_document(text: str, title: str = "none") -> list:
    """Mengubah potongan dokumen menjadi embedding."""

    formatted_text = f"title: {title} | text: {text}"

    result = client.models.embed_content(
        model=MODEL_NAME,
        contents=formatted_text,
        config=types.EmbedContentConfig(
            output_dimensionality=EMBEDDING_DIMENSION
        )
    )

    return result.embeddings[0].values


def embed_query(query: str) -> list:
    """Mengubah pertanyaan pengguna menjadi embedding."""

    formatted_query = f"task: search result | query: {query}"

    result = client.models.embed_content(
        model=MODEL_NAME,
        contents=formatted_query,
        config=types.EmbedContentConfig(
            output_dimensionality=EMBEDDING_DIMENSION
        )
    )

    return result.embeddings[0].values
