import streamlit as st
from services.api_client import upload_document


def render_document_upload():
    st.subheader("Upload Dokumen")
    uploaded_file = st.file_uploader(
        "Pilih file (PDF, DOCX, TXT)",
        type=["pdf", "docx", "txt"],
        help="Dokumen akan diekstrak, di-chunk, dan disimpan ke ChromaDB.",
    )

    if uploaded_file is not None:
        st.caption(f"File terpilih: **{uploaded_file.name}**")
        if st.button("Proses Dokumen", use_container_width=True, type="primary"):
            with st.spinner("Memproses & menyimpan dokumen..."):
                result = upload_document(
                    file_name=uploaded_file.name,
                    file_bytes=uploaded_file.getvalue(),
                    content_type=uploaded_file.type,
                )

            if result["success"]:
                data = result["data"]
                filename = data.get("filename", uploaded_file.name)
                total_chunks = data.get("total_chunks", "-")
                message = data.get("message", "Dokumen berhasil diunggah dan diproses.")

                st.success(f"{message}\n\n📄 **{filename}** (`{total_chunks}` chunk)")

                if "uploaded_docs" not in st.session_state:
                    st.session_state.uploaded_docs = []
                if filename not in st.session_state.uploaded_docs:
                    st.session_state.uploaded_docs.append(filename)
            else:
                st.error(result["error"])