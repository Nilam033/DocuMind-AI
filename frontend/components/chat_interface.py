import streamlit as st
from services.api_client import ask_question


def _render_sources(sources):
    """Menampilkan daftar sumber referensi (nama dokumen dan chunk)."""
    if not sources:
        return

    with st.expander("Lihat Sumber Referensi"):
        if isinstance(sources, list):
            for idx, src in enumerate(sources, start=1):
                if isinstance(src, dict):
                    doc_name = src.get("document") or src.get("source") or src.get("filename") or "Dokumen"
                    chunk_id = src.get("chunk_id") or src.get("chunk") or idx
                    st.markdown(f"**{idx}. `{doc_name}`** — Chunk `{chunk_id}`")
                else:
                    st.markdown(f"- {src}")
        else:
            st.write(sources)


def render_chat_interface():
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Tampilkan riwayat percakapan
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and msg.get("sources"):
                _render_sources(msg["sources"])

    # Input pertanyaan baru
    if prompt := st.chat_input("Tanyakan sesuatu tentang dokumen yang diunggah..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Mencari informasi & menyusun jawaban..."):
                result = ask_question(prompt)

            if result["success"]:
                data = result["data"]
                answer = (
                    data.get("answer")
                    or data.get("response")
                    or data.get("message")
                    or str(data)
                )
                sources = data.get("sources") or data.get("references") or []

                st.markdown(answer)
                _render_sources(sources)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "sources": sources,
                    }
                )
            else:
                error_msg = result["error"]
                st.error(error_msg)
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": f"⚠️ {error_msg}",
                    }
                )