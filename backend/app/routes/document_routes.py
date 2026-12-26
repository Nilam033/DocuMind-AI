from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import shutil

from backend.app.services.document_processor import extract_document
from backend.app.services.text_chunker import chunk_text
from backend.app.services.vector_store import store_chunks
from backend.app.services.vector_store import store_chunks, collection

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    allowed_extensions = {".pdf", ".docx", ".txt"}

    extension = Path(file.filename).suffix.lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Format file tidak didukung. Gunakan PDF, DOCX, atau TXT."
        )

    file_path = UPLOAD_DIR / Path(file.filename).name

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        extracted_data = extract_document(str(file_path))
        chunks = chunk_text(extracted_data)
        total_chunks = store_chunks(chunks)

        return {
            "message": "Dokumen berhasil diunggah dan diproses.",
            "filename": file.filename,
            "total_chunks": total_chunks
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

    finally:
        await file.close()

@router.get("/")
async def get_documents():
    """
    Mengambil daftar dokumen yang tersimpan di ChromaDB.
    """

    try:
        results = collection.get(
            include=["metadatas"]
        )

        documents = {}

        for metadata in results["metadatas"]:
            if not metadata:
                continue

            filename = metadata["source"]

            if filename not in documents:
                documents[filename] = {
                    "filename": filename,
                    "total_chunks": 0
                }

            documents[filename]["total_chunks"] += 1

        return {
            "total_documents": len(documents),
            "documents": list(documents.values())
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )