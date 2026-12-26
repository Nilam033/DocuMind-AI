import chromadb
import uuid

from pathlib import Path

from backend.app.services.embedding_service import (
    embed_document,
    embed_query
)


# Menyiapkan penyimpanan ChromaDB secara lokal
BASE_DIR = Path(__file__).resolve().parents[3]
DB_PATH = BASE_DIR / "chroma_db"

client = chromadb.PersistentClient(
    path=str(DB_PATH)
)

collection = client.get_or_create_collection(
    name="documind_documents",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks: list) -> int:
    """
    Mengubah chunks menjadi embedding
    dan menyimpannya ke ChromaDB.
    """

    if not chunks:
        raise ValueError("Tidak ada chunk untuk disimpan.")

    # Hapus data lama dari sumber yang sama
    sources = set(item["source"] for item in chunks)

    for source in sources:
        collection.delete(
            where={"source": source}
        )

    ids = []
    documents = []
    embeddings = []
    metadatas = []

    for chunk in chunks:
        vector = embed_document(
            chunk["text"],
            title=chunk["source"]
        )

        ids.append(str(uuid.uuid4()))
        documents.append(chunk["text"])
        embeddings.append(vector)

        metadatas.append({
            "source": chunk["source"],
            "location": chunk["location"],
            "chunk_id": chunk["chunk_id"]
        })

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(ids)


def search_chunks(query: str, top_k: int = 3) -> list:
    """
    Mencari chunk yang paling relevan
    berdasarkan pertanyaan pengguna.
    """

    if not query.strip():
        raise ValueError("Pertanyaan tidak boleh kosong.")

    total_documents = collection.count()

    if total_documents == 0:
        return []

    query_vector = embed_query(query)

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=min(top_k, total_documents),
        include=["documents", "metadatas", "distances"]
    )

    matched_chunks = []

    print("\n=== HASIL RETRIEVAL ===")
    
    for i in range(len(results["ids"][0])):
        matched_chunks.append({
            "text": results["documents"][0][i],
            "source": results["metadatas"][0][i]["source"],
            "location": results["metadatas"][0][i]["location"],
            "chunk_id": results["metadatas"][0][i]["chunk_id"],
            "distance": results["distances"][0][i]
        })

        print(
            f"Source: {results['metadatas'][0][i]['source']} | "
            f"Chunk: {results['metadatas'][0][i]['chunk_id']} | "
            f"Distance: {results['distances'][0][i]}"
        )

    return matched_chunks


def get_collection_count() -> int:
    """Menghitung jumlah chunk yang tersimpan."""

    return collection.count()
