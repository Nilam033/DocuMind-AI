import requests

BASE_URL = "http://127.0.0.1:8000"
UPLOAD_ENDPOINT = f"{BASE_URL}/documents/upload"
DOCUMENTS_ENDPOINT = f"{BASE_URL}/documents/"
CHAT_ENDPOINT = f"{BASE_URL}/chat/ask"


def _extract_error(response: requests.Response) -> str:
    """Mengambil pesan error 'detail' dari respons FastAPI."""
    try:
        data = response.json()
        if "detail" in data:
            return data["detail"]
    except ValueError:
        pass
    return response.text or f"Error {response.status_code}"


def upload_document(file_name: str, file_bytes: bytes, content_type: str) -> dict:
    """Mengirim file dokumen ke backend FastAPI."""
    try:
        files = {
            "file": (file_name, file_bytes, content_type or "application/octet-stream")
        }
        # Timeout dinaikkan menjadi 300 detik (5 menit) untuk PDF yang halamannya banyak
        response = requests.post(UPLOAD_ENDPOINT, files=files, timeout=300)

        if response.status_code == 200:
            return {"success": True, "data": response.json()}
        return {
            "success": False,
            "error": _extract_error(response),
        }
    except requests.exceptions.ConnectionError:
        return {
            "success": False,
            "error": "Tidak dapat terhubung ke backend. Pastikan server FastAPI sudah berjalan di http://127.0.0.1:8000",
        }
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Waktu tunggu habis saat memproses dokumen (lebih dari 5 menit).",
        }
    except Exception as e:
        return {"success": False, "error": f"Terjadi kesalahan: {str(e)}"}


def ask_question(question: str) -> dict:
    """Mengirim pertanyaan pengguna ke endpoint chat RAG."""
    try:
        payload = {"question": question}
        response = requests.post(CHAT_ENDPOINT, json=payload, timeout=120)

        if response.status_code == 200:
            return {"success": True, "data": response.json()}
        return {
            "success": False,
            "error": _extract_error(response),
        }
    except requests.exceptions.ConnectionError:
        return {
            "success": False,
            "error": "Tidak dapat terhubung ke backend. Pastikan server FastAPI sudah berjalan.",
        }
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Waktu tunggu habis saat mencari jawaban.",
        }
    except Exception as e:
        return {"success": False, "error": f"Terjadi kesalahan: {str(e)}"}

def get_documents() -> dict:
    """Mengambil daftar dokumen yang tersimpan di backend."""
    try:
        response = requests.get(DOCUMENTS_ENDPOINT, timeout=30)

        if response.status_code == 200:
            return {
                "success": True,
                "data": response.json()
            }

        return {
            "success": False,
            "error": _extract_error(response)
        }

    except requests.exceptions.ConnectionError:
        return {
            "success": False,
            "error": "Tidak dapat terhubung ke backend."
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Waktu tunggu mengambil daftar dokumen habis."
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Terjadi kesalahan: {str(e)}"
        }