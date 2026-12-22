from fastapi import FastAPI
from .core.config import settings
app=FastAPI(
    title="Multi Tenant RAG Platform",
    description="Enterprise Knowledge Management Platform",
    version="1.0.0"
    )

@app.get("/")
def root():
    return {"message": "Welcome to Multi Tenant RAG Platform"}


@app.get("/health")
def health():
    return {"status": "healthy"}


