import time
from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from streamlit import success
from app.retrieval import retrieve
from app.llm import generate_answer
from app.ingestion import ingest_single_pdf
import shutil
import os
from fastapi import HTTPException

app = FastAPI()
query_history = []
class QueryRequest(BaseModel):
    question: str
    selected_document: str | None = None


# -------- Evaluation Function --------
def evaluate_answer(answer, context):
    answer_words = set(answer.lower().split())
    context_words = set(context.lower().split())

    if len(answer_words) == 0:
        return 0.0

    overlap = answer_words.intersection(context_words)
    score = len(overlap) / len(answer_words)

    return round(score, 2)


@app.post("/ask")
def ask_question(request: QueryRequest):

    start = time.time()

    context, sources, selected_doc = retrieve(
        request.question,
        request.selected_document
    )

    mid = time.time()

    answer = generate_answer(context, request.question)

    end = time.time()

    return {
        "question": request.question,
        "answer": answer,
        "sources": list(set(sources)),
        "selected_document": selected_doc,
        # "retrieval_time": round(mid - start, 2),
        # "generation_time": round(end - mid, 2)
    }

    query_history.append(response_payload)

    print("Retrieval time:", round(mid - start, 2))
    print("Generation time:", round(end - mid, 2))
    print("Faithfulness score:", faithfulness_score)

    return response_payload


@app.get("/history")
def get_history():
    return query_history


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = f"data/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    success = ingest_single_pdf(file.filename)

    if not success:
        raise HTTPException(status_code=400, detail="PDF has no readable text.")

    return {"message": f"{file.filename} uploaded and indexed successfully"}


@app.get("/documents")
def list_documents():
    docs = os.listdir("vectorstore/")
    return {"documents": docs}


@app.delete("/delete/{doc_name}")
def delete_doc(doc_name: str):

    vector_path = f"vectorstore/{doc_name}"
    data_path = f"data/{doc_name}.pdf"

    deleted_any = False

    # Delete vector index
    if os.path.exists(vector_path):
        shutil.rmtree(vector_path)
        deleted_any = True

    # Delete original PDF
    if os.path.exists(data_path):
        os.remove(data_path)
        deleted_any = True

    if not deleted_any:
        raise HTTPException(status_code=404, detail="Document not found")

    return {"message": "Document completely deleted"}