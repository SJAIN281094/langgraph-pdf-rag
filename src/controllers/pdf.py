from fastapi import APIRouter, File, UploadFile
from src.services.pdf_service import PDFService

router = APIRouter(prefix="/pdf", tags=["PDF"])

@router.post("/upload")
async def upload_file(file: UploadFile):
    pdf_service = PDFService()
    return await pdf_service.upload_pdf(file)
