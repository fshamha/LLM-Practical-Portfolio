import streamlit as st

from ingest import ingest_pdf, list_documents
from rag_pipeline import ask_university


# Page configuration
st.set_page_config(
    page_title="University AI Assistant",
    page_icon="🎓",
    layout="wide"
)

MODE_LABELS = {
    "baseline": "Basic RAG (Vector Search)",
    "hybrid": "Advanced RAG (Hybrid + Reranking)"
}


# Application header
st.title("🎓 University AI Assistant")
st.caption("Document-based University Knowledge System")


# Sidebar
with st.sidebar:

    st.header("📚 Knowledge Base")

    # Retrieval settings
    st.subheader("Retrieval Settings")

    retrieval_mode = st.radio(
        "Select retrieval method",
        ["baseline", "hybrid"],
        index=1,
        format_func=lambda mode: MODE_LABELS[mode]
    )

    st.caption(
        "Compare traditional vector retrieval "
        "with enhanced hybrid retrieval."
    )

    st.divider()

    # PDF upload
    uploaded_files = st.file_uploader(
        "Upload university PDF documents",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Process Documents", type="primary"):

        if uploaded_files:

            progress = st.progress(0)

            for i, uploaded_file in enumerate(uploaded_files):

                try:
                    with st.spinner(
                        f"Processing {uploaded_file.name}..."
                    ):
                        message = ingest_pdf(uploaded_file)

                    st.success(message)

                except Exception as e:
                    st.error(
                        f"Failed: {uploaded_file.name} - {e}"
                    )

                progress.progress(
                    (i + 1) / len(uploaded_files)
                )

        else:
            st.warning("Please select PDF files first.")

    st.divider()

    # Stored documents
    st.subheader("Stored Documents")

    documents = list_documents()

    if documents:
        st.write(f"PDF files: {len(documents)}")

        for doc in documents:
            display_name = doc.name.split("_", 1)[-1]
            st.write(f"📄 {display_name}")

    else:
        st.info("No PDFs stored yet.")

    st.divider()

    # Clear conversation
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# Display retrieved sources
def display_sources(sources):

    if sources:
        with st.expander("View Retrieved Sources"):

            for i, source in enumerate(sources, start=1):

                st.write(
                    f"[Source {i}] "
                    f"{source['document']} "
                    f"— Page {source['page']}"
                )


# Chat interface
st.header("💬 Ask the University Assistant")

st.caption(
    f"Active retrieval method: "
    f"{MODE_LABELS[retrieval_mode]}"
)


# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message.get("mode"):
            st.caption(
                MODE_LABELS[message["mode"]]
            )

        st.markdown(message["content"])

        display_sources(
            message.get("sources", [])
        )


# Receive user question
question = st.chat_input(
    "Ask a question about the university..."
)


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        st.caption(MODE_LABELS[retrieval_mode])

        with st.spinner("Searching university documents..."):

            try:
                result = ask_university(
                    question,
                    mode=retrieval_mode
                )

                st.markdown(result["answer"])

                display_sources(result["sources"])

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources": result["sources"],
                    "mode": retrieval_mode
                })

            except Exception as e:
                st.error(f"Error: {e}")