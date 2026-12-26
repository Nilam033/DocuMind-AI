from pathlib import Path

from pypdf import PdfReader
from docx import Document


def extract_pdf(file_path: str) -> list:
    """Mengekstrak teks dari setiap halaman PDF."""

    reader = PdfReader(file_path)
    results = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            results.append({
                "text": text.strip(),
                "source": Path(file_path).name,
                "location": f"Halaman {page_number}"
            })

    return results


def extract_docx(file_path: str) -> list:
    """Mengekstrak teks dari dokumen Word."""

    document = Document(file_path)

    paragraphs = [
        paragraph.text.strip()
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    # Mengambil teks dari tabel jika tersedia
    for table in document.tables:
        for row in table.rows:
            row_text = " | ".join(
                cell.text.strip() for cell in row.cells
            )
            if row_text.strip():
                paragraphs.append(row_text)

    text = "\n".join(paragraphs)

    if not text.strip():
        raise ValueError("Dokumen Word tidak memiliki teks.")

    return [{
        "text": text,
        "source": Path(file_path).name,
        "location": "Isi dokumen"
    }]


def extract_txt(file_path: str) -> list:
    """Mengekstrak teks dari file TXT."""

    with open(file_path, "r", encoding="utf-8-sig") as file:
        text = file.read().strip()

    if not text:
        raise ValueError("File TXT kosong.")

    return [{
        "text": text,
        "source": Path(file_path).name,
        "location": "Isi dokumen"
    }]


def extract_document(file_path: str) -> list:
    """Memilih metode ekstraksi berdasarkan ekstensi file."""

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        results = extract_pdf(file_path)

    elif extension == ".docx":
        results = extract_docx(file_path)

    elif extension == ".txt":
        results = extract_txt(file_path)

    else:
        raise ValueError(
            f"Format {extension} tidak didukung."
        )

    if not results:
        raise ValueError(
            "Tidak ditemukan teks yang dapat diekstrak."
        )

    return results
