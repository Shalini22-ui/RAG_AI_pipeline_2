from fastapi import FastAPI
from pydantic import BaseModel

from db.retriever import retrieve

app = FastAPI(
    title="RAG Pipeline API",
    description="Document Retrieval API",
    version="1.0.0"
)


class QueryRequest(BaseModel):
    query: str


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "RAG API Running"
    }


@app.post("/search")
def search_documents(request: QueryRequest):

    results = retrieve(
        query=request.query,
        k=3
    )

    return {
        "query": request.query,
        "retrieved_chunks": results
    }