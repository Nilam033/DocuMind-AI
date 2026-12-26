def chunk_text(
    extracted_data: list,
    chunk_size: int = 800,
    overlap: int = 120
) -> list:
    """
    Membagi teks dokumen menjadi beberapa chunk.
    Setiap chunk tetap menyimpan informasi sumber.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size harus lebih dari 0.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap harus lebih kecil dari chunk size."
        )

    chunks = []
    step = chunk_size - overlap

    for item in extracted_data:
        text = item["text"].strip()

        if not text:
            continue

        start = 0
        chunk_number = 1

        while start < len(text):
            end = min(start + chunk_size, len(text))

            chunk_content = text[start:end].strip()

            if chunk_content:
                chunks.append({
                    "text": chunk_content,
                    "source": item["source"],
                    "location": item["location"],
                    "chunk_id": chunk_number
                })

            if end == len(text):
                break

            start += step
            chunk_number += 1

    return chunks
