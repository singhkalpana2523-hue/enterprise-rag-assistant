import os
import math
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

VECTOR_BASE = "vectorstore/"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def cosine_similarity(a, b):
    dot = sum(i*j for i, j in zip(a, b))
    norm_a = math.sqrt(sum(i*i for i in a))
    norm_b = math.sqrt(sum(i*i for i in b))
    return dot / (norm_a * norm_b)


def select_best_document(query):

    query_vector = embeddings.embed_query(query)

    best_doc = None
    best_score = -1

    for folder in os.listdir(VECTOR_BASE):

        try:
            vectorstore = FAISS.load_local(
                f"{VECTOR_BASE}{folder}",
                embeddings,
                allow_dangerous_deserialization=True
            )

            # Take first document chunk as representative
            docs = vectorstore.similarity_search(query, k=1)

            if not docs:
                continue

            doc_vector = embeddings.embed_query(docs[0].page_content)

            score = cosine_similarity(query_vector, doc_vector)

            if score > best_score:
                best_score = score
                best_doc = folder

        except:
            continue

    return best_doc


def retrieve(query, selected_doc=None):

    if selected_doc:
        best_document = selected_doc
    else:
        best_document = select_best_document(query)

    if not best_document:
        return "", [], None

    vectorstore = FAISS.load_local(
        f"vectorstore/{best_document}",
        embeddings,
        allow_dangerous_deserialization=True
    )

    results = vectorstore.max_marginal_relevance_search(
        query,
        k=5,
        fetch_k=10
    )

    contexts = []
    sources = []

    for doc in results:
        contexts.append(doc.page_content)

        source = doc.metadata.get("source", best_document)
        page = doc.metadata.get("page", "N/A")

        sources.append(f"{source} - Page {page}")

    combined_context = "\n\n".join(contexts)

    return combined_context, sources, best_document