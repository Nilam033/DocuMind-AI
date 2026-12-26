
from backend.app.services.rag_service import ask_document

question = "Apa saja tahapan algoritma data mining?"

try:
    result = ask_document(question)

    print("=" * 50)
    print("DOCUMIND AI - HASIL ANALISIS")
    print("=" * 50)

    print("\nPERTANYAAN:")
    print(question)

    print("\nJAWABAN AI:")
    print(result["answer"])

    print("\nREFERENSI SUMBER:")

    for source in result["sources"]:
        print("Dokumen:", source["document"])
        print("Lokasi:", source["location"])
        print("Chunk:", source["chunk_id"])
        print("-" * 30)

except Exception as error:
    print("RAG ERROR:", error)
