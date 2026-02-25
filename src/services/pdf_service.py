import os
from PyPDF2 import PdfReader
from src.services.vector_db import VectorDB
from src.services.ai_model import AIModel

class PDFService:
    def __init__(self):
        self.ai_model = AIModel()
        self.vector_db = VectorDB()
        self.upload_dir = "uploads"
        os.makedirs(self.upload_dir, exist_ok=True)

    def split_pdf_in_chunks(file_path, chunk_size=1000, chunk_overlap=100):
        reader = PdfReader(file_path)
        full_text = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"

        full_text = full_text.strip()
        if not full_text:
            return []

        # Split into overlapping chunks
        chunks = []
        start = 0
        while start < len(full_text):
            end = start + chunk_size
            chunks.append(full_text[start:end])
            start += chunk_size - chunk_overlap

        return chunks        

    async def upload_pdf(self, file):
        file_path = os.path.join(self.upload_dir, file.filename)
        contents = await file.read()
        with open(file_path, "wb") as f:
            f.write(contents)
        chunks = PDFService.split_pdf_in_chunks(file_path)
        print("chunks", chunks)
        embeddings = [self.ai_model.get_embedding(chunk) for chunk in chunks]
        print("embeddings", embeddings)
        self.vector_db.add_chunks(chunks, embeddings)

        return {"filename": file.filename, "content_type": file.content_type, "chunks": chunks, "file_path":file_path, "embeddings":embeddings}

