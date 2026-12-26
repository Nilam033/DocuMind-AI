
import streamlit as st
from components.document_upload import render_document_upload
from services.api_client import get_documents


def render_sidebar():
    with st.sidebar:
        st.title("📄 DocuMind AI")
        st.caption("Asisten Analisis Dokumen berbasis RAG")
        st.divider()

        render_document_upload()

        st.divider()
        st.subheader("Dokumen Tersimpan")

        result = get_documents()

        if result["success"]:
            documents = result["data"].get("documents", [])

            if documents:
                st.caption(
                    f"Total {len(documents)} dokumen tersimpan"
                )

                for doc in documents:
                    st.markdown(
                        f"- ✅ `{doc['filename']}`"
                    )
                    st.caption(
                        f"  {doc['total_chunks']} chunk"
                    )
            else:
                st.caption("Belum ada dokumen yang diunggah.")
        else:
            st.error(result["error"])

        st.divider()

        if st.button("Hapus Riwayat Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
