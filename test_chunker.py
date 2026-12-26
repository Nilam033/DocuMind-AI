from backend.app.services.document_processor import extract_document
from backend.app.services.text_chunker import chunk_text

file_path = "data/uploads/tugas Besar DM.docx"

try:
    extracted_data = extract_document(file_path)

    chunks = chunk_text(
        extracted_data,
        chunk_size=800,
        overlap=120
    )

    print("CHUNKING BERHASIL!")
    print("Jumlah chunk:", len(chunks))

    for chunk in chunks:
        print("\nChunk ID:", chunk["chunk_id"])
        print("Sumber:", chunk["source"])
        print("Lokasi:", chunk["location"])
        print("Panjang teks:", len(chunk["text"]))
        print("Isi:", chunk["text"][:150], "...")

except Exception as error:
    print("Terjadi kesalahan:", error)
