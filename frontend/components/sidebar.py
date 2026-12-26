import streamlit as st
from components.document_upload import render_document_upload


def render_sidebar():
    with st.sidebar:
        st.title("📄 DocuMind AI")
        st.caption("Asisten Analisis Dokumen berbasis RAG")
        st.divider()

        render_document_upload()

        st.divider()
        st.subheader("Dokumen Sesi Ini")
        uploaded_docs = st.session_state.get("uploaded_docs", [])
        if uploaded_docs:
            for doc in uploaded_docs:
                st.markdown(f"- ✅ `{doc}`")
        else:
            st.caption("Belum ada dokumen yang diunggah.")

        st.divider()
        if st.button("Hapus Riwayat Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()