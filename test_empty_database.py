from backend.app.services.vector_store import collection

# Ambil seluruh ID dokumen dalam ChromaDB
results = collection.get()

# Hapus seluruh dokumen dari collection
if results["ids"]:
    collection.delete(ids=results["ids"])
    print("ChromaDB berhasil dikosongkan.")
else:
    print("ChromaDB memang sudah kosong.")

print("Total dokumen:", collection.count())