
from backend.app.services.embedding_service import embed_document

sample_text = """
DocuMind AI merupakan aplikasi chatbot
untuk menganalisis dokumen menggunakan
teknologi Retrieval-Augmented Generation.
"""

try:
    vector = embed_document(
        sample_text,
        title="Dokumen Pengujian"
    )

    print("EMBEDDING BERHASIL!")
    print("Model: Gemini Embedding 2")
    print("Dimensi vektor:", len(vector))
    print("Contoh 5 nilai pertama:", vector[:5])

except Exception as error:
    print("EMBEDDING GAGAL:", error)
