from typing import Optional
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from app import db
from app.models import ApplicationRequest
from app.services import build_context, render_document, OUTPUT_DIR

app = FastAPI(title="Application Document Generator")

db.init_db()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/generate")
def generate(request: ApplicationRequest):
    data = request.model_dump()
    context = build_context(data)
    file_path = render_document(context)
    doc_id = db.save_document(context["applicant_name"], str(file_path), context["total"], application_date=request.application_date)
    return {
        "id": doc_id,
        "file_path": str(file_path),
        "total": context["total_display"],
    }


@app.get("/documents")
def documents(name: Optional[str] = None):
    if name:
        return db.search_documents(name)
    return db.list_documents()


@app.get("/reports/monthly")
def reports_monthly(year: int = Query(..., ge=1, le=9999)):
    return db.monthly_report(year)


@app.get("/documents/{id}/download")
def download_document(id: int):
    record = db.get_document(id)
    if not record:
        raise HTTPException(status_code=404, detail="Document not found")

    file_path = Path(record["file_path"])
    if not file_path.is_absolute():
        file_path = OUTPUT_DIR.parent / file_path

    file_path = file_path.resolve()
    if not file_path.is_relative_to(OUTPUT_DIR.resolve()) or not file_path.is_file() or file_path.suffix.lower() != ".docx":
        raise HTTPException(status_code=404, detail="Document file not found")

    return FileResponse(
        path=file_path,
        filename=file_path.name,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )