import os
import tempfile
import streamlit as st

from loaders.loader import load_document
from utils.splitter import split_documents
from vectorstore.vectordb import create_vector_store
from chains.rag_chain import get_chain

st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 GenAI RAG Chatbot")

# -------------------------------
# Session State
# -------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "db" not in st.session_state:
    st.session_state.db = None

if "knowledge_loaded" not in st.session_state:
    st.session_state.knowledge_loaded = False


# -------------------------------
# Sidebar
# -------------------------------

st.sidebar.header("Knowledge Source")

uploaded_file = st.sidebar.file_uploader(
    "Upload PDF or Word",
    type=["pdf", "docx"]
)

website = st.sidebar.text_input(
    "Website URL"
)

if st.sidebar.button("Process Knowledge"):

    with st.spinner("Processing documents..."):

        if uploaded_file:

            suffix = os.path.splitext(uploaded_file.name)[1]

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=suffix
            ) as tmp:

                tmp.write(uploaded_file.read())
                path = tmp.name

            docs = load_document(path)

        elif website:

            docs = load_document(website)

        else:

            st.sidebar.warning(
                "Upload a file or enter a website URL."
            )
            st.stop()

        chunks = split_documents(docs)

        db = create_vector_store(chunks)

        st.session_state.db = db
        st.session_state.knowledge_loaded = True

    st.sidebar.success("Knowledge Base Ready!")

# -------------------------------
# Display Previous Chat
# -------------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

# -------------------------------
# Chat Input
# -------------------------------

question = st.chat_input(
    "Ask me anything..."
)

if question:

    # Show User Message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    # ----------------------------
    # If knowledge exists use RAG
    # ----------------------------

    if st.session_state.db:

        retriever = st.session_state.db.as_retriever(

            search_type="mmr",

            search_kwargs={
                "k": 5,
                "fetch_k": 20
            }
        )

        retrieved_docs = retriever.invoke(question)

        context = "\n\n".join(
            doc.page_content
            for doc in retrieved_docs
        )

        chain = get_chain()

        answer = chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        sources = []

        for doc in retrieved_docs:

            source = doc.metadata.get("source", "Unknown")

            page = doc.metadata.get("page", "-")

            sources.append(f"{source} | Page {page}")

    # ----------------------------
    # No document uploaded
    # ----------------------------

    else:

        chain = get_chain()

        answer = chain.invoke(
            {
                "context": "",
                "question": question
            }
        )

        sources = []

    # ----------------------------
    # Show Assistant Message
    # ----------------------------

    with st.chat_message("assistant"):

        st.markdown(answer)

        if sources:

            with st.expander("Sources"):

                for s in sorted(set(sources)):

                    st.write(s)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )