import os
import shutil
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DATA_PATH = "data/"
VECTOR_BASE = "vectorstore/"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def ingest_single_pdf(file_name):

    file_path = os.path.join(DATA_PATH, file_name)

    if not os.path.exists(file_path):
        print("File does not exist.")
        return False

    loader = PyPDFLoader(file_path)
    docs = loader.load()

    if not docs:
        print("No pages found.")
        return False

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(docs)

    # 🔴 CRITICAL SAFETY CHECK
    if not chunks:
        print("No extractable text found.")
        return False

    doc_name = file_name.replace(".pdf", "")
    save_path = os.path.join(VECTOR_BASE, doc_name)

    if os.path.exists(save_path):
        shutil.rmtree(save_path)

    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(save_path)

    print(f"{doc_name} indexed successfully.")
    return True