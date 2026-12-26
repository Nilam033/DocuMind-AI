from backend.app.services.document_processor import extract_document

file_path = "data/uploads/contoh.txt"
#file_path = "data/uploads/pedoman-pkti-2023.pdf"
#file_path = "data/uploads/tugas Besar DM.docx"

try:
    results = extract_document(file_path)

    print("EKSTRAKSI BERHASIL!")
    print("Jumlah bagian:", len(results))

    for item in results:
        print("\nSumber:", item["source"])
        print("Lokasi:", item["location"])
        print("Isi:", item["text"])

except Exception as error:
    print("Terjadi kesalahan:", error)
