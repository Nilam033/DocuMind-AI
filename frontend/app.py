import os
import streamlit as st
from components.sidebar import render_sidebar
from components.chat_interface import render_chat_interface

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📄",
    layout="wide",
)


def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "style.css")
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def main():
    load_css()
    render_sidebar()

    st.markdown(
        """
        <div class="hero-card">
            <span class="hero-badge">AI Document Assistant • RAG</span>
            <h1>📄 DocuMind AI</h1>
            <p>Ubah dokumen PDF, DOCX, dan TXT menjadi asisten pintar. Tanyakan apa saja dan dapatkan jawaban akurat lengkap dengan sumber referensinya.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_chat_interface()


if __name__ == "__main__":
    main()