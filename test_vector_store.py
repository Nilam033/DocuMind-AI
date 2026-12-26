from backend.app.services.document_processor import extract_document
from backend.app.services.text_chunker import chunk_text

from backend.app.services.vector_store import (
    store_chunks,
    search_chunks,
    get_collection_count
)


# 1. Membaca dokumen
file_path = "data/uploads/tugas Besar DM.docx"

try:
    extracted_data = extract_document(file_path)

    # 2. Memecah dokumen menjadi chunks
    chunks = chunk_text(
        extracted_data,
        chunk_size=800,
        overlap=120
    )

    print("Jumlah chunks:", len(chunks))

    # 3. Menyimpan chunks ke ChromaDB
    stored = store_chunks(chunks)

    print("\nPENYIMPANAN BERHASIL!")
    print("Chunks disimpan:", stored)
    print("Total data ChromaDB:", get_collection_count())

    # 4. Menguji pencarian semantik
    question = "Apa saja tahapan algoritma data mining?"

    print("\nPertanyaan:", question)

    results = search_chunks(question, top_k=3)

    print("\nHASIL PENCARIAN:")

    for index, result in enumerate(results, start=1):
        print(f"\nHasil ke-{index}")
        print("Sumber:", result["source"])
        print("Lokasi:", result["location"])
        print("Chunk:", result["chunk_id"])
        print("Distance:", round(result["distance"], 4))
        print("Isi:", result["text"][:200], "...")

except Exception as error:
    print("\nPENGUJIAN GAGAL:", error)
