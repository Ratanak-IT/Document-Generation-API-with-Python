from fastapi import FastAPI
from app.routers import documents

app = FastAPI(
    title="Document Generation API",
    description="Generate HTML, PDF, and Word (.docx) invoices from JSON data.",
    version="1.0.0",
)

app.include_router(documents.router)


@app.get("/", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "ok", "docs": "/docs"}