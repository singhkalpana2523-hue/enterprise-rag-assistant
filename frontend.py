import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Enterprise Knowledge AI Assistant", layout="wide")

st.title("Enterprise Knowledge AI Assistant")
st.caption("Secure Document Intelligence System")

# ----------------------------
# Upload Section
# ----------------------------

with st.container():
    st.subheader("Upload New Document")

    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

    if uploaded_file is not None:
        files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}

        with st.spinner("Uploading and indexing document..."):
            response = requests.post(f"{API_URL}/upload", files=files)

        if response.status_code == 200:
            st.success("Document uploaded and indexed successfully.")
            # st.rerun()
        else:
            st.error("Upload failed. Check document format.")

st.divider()

# ----------------------------
# Fetch Documents
# ----------------------------

doc_response = requests.get(f"{API_URL}/documents")

if doc_response.status_code == 200:
    documents = doc_response.json().get("documents", [])
else:
    documents = []

# ----------------------------
# Sidebar - Documents
# ----------------------------

st.sidebar.header("Document Control Panel")
st.sidebar.caption(f"{len(documents)} documents indexed")

for doc in documents:
    col1, col2 = st.sidebar.columns([4, 1])

    with col1:
        st.write(doc)

    with col2:
        if st.button("🗑", key=f"delete_{doc}"):
            delete_response = requests.delete(f"{API_URL}/delete/{doc}")

            if delete_response.status_code == 200:
                st.sidebar.success("Deleted")
                st.rerun()
            else:
                st.sidebar.error("Delete failed")

st.sidebar.divider()

# ----------------------------
# Mode Selection
# ----------------------------

mode = st.sidebar.radio(
    "Document Selection Mode",
    ["Auto Select", "Manual Select"]
)

selected_document = None

if mode == "Manual Select" and documents:
    selected_document = st.sidebar.selectbox(
        "Choose Document",
        documents
    )

# ----------------------------
# Question Section
# ----------------------------

st.subheader("Ask a Question")

question = st.text_input("Enter your query")

if st.button("Submit") and question:

    with st.spinner("Analyzing documents..."):

        payload = {
            "question": question,
            "selected_document": selected_document
        }

        response = requests.post(f"{API_URL}/ask", json=payload)

        if response.status_code != 200:
            st.error("Backend error")
        else:
            data = response.json()

            st.divider()

            st.subheader("Answer")
            st.write(data["answer"])

            st.caption(f"Selected Document: {data['selected_document']}")

            st.subheader("Sources")
            for src in data["sources"]:
                st.write("•", src)