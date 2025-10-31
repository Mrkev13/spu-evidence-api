
# spu_api.py
```python
from fastapi import FastAPI, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from uuid import uuid4
import json, os

# ---------- App + Swagger na /api ----------
app = FastAPI(
    title="SPU Evidence API",
    version="0.1",
    docs_url="/api",          # Swagger UI na /api
    redoc_url=None,           # ReDoc vypnuto dle zadání
)

# ---------- CORS ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost", "http://localhost:8000", "http://127.0.0.1:8000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- In-memory úložiště pro demo ----------
STUDENTS = []
CATEGORIES = []
RECOMMENDATIONS = []
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ---------- Pydantic modely ----------
class StudentIn(BaseModel):
    firstName: str
    lastName: str
    className: str

class StudentOut(StudentIn):
    id: str

class CategoryIn(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryOut(CategoryIn):
    id: str

class RecommendationIn(BaseModel):
    studentId: str
    categoryId: str
    parameters: Optional[dict] = None
    issuedBy: str
    issuedAt: str

class RecommendationOut(RecommendationIn):
    id: str

# ---------- Endpointy ----------
@app.get("/students", response_model=List[StudentOut], tags=["Students"], summary="Seznam žáků")
def list_students():
    return STUDENTS

@app.post("/students", response_model=StudentOut, status_code=201, tags=["Students"], summary="Vytvořit žáka")
def create_student(data: StudentIn):
    s = {"id": str(uuid4()), **data.dict()}
    STUDENTS.append(s)
    return s

@app.get("/categories", response_model=List[CategoryOut], tags=["Categories"], summary="Seznam kategorií")
def list_categories():
    return CATEGORIES

@app.post("/categories", response_model=CategoryOut, status_code=201, tags=["Categories"], summary="Vytvořit kategorii")
def create_category(data: CategoryIn):
    c = {"id": str(uuid4()), **data.dict()}
    CATEGORIES.append(c)
    return c

@app.get("/recommendations", response_model=List[RecommendationOut], tags=["Recommendations"], summary="Seznam doporučení")
def list_recommendations():
    return RECOMMENDATIONS

@app.post("/recommendations", response_model=RecommendationOut, status_code=201, tags=["Recommendations"], summary="Vytvořit doporučení")
def create_recommendation(data: RecommendationIn):
    # jednoduché validace existence ID (demo: pouze kontrola, že něco existuje v přehledech)
    if not any(s["id"] == data.studentId for s in STUDENTS):
        raise HTTPException(status_code=400, detail="Unknown studentId")
    if not any(c["id"] == data.categoryId for c in CATEGORIES):
        raise HTTPException(status_code=400, detail="Unknown categoryId")
    r = {"id": str(uuid4()), **data.dict()}
    RECOMMENDATIONS.append(r)
    return r

@app.post("/upload", tags=["Documents"], summary="Upload dokumentu k žákovi")
def upload_document(student_id: str = Form(...), file: UploadFile = None):
    if file is None:
        raise HTTPException(status_code=400, detail="Soubor chybí")
    fname = f"{student_id}_{file.filename}"
    path = os.path.join(UPLOAD_DIR, fname)
    with open(path, "wb") as f:
        f.write(file.file.read())
    return {"message": "Soubor uložen", "path": path}

@app.get("/health", tags=["Health"], summary="Health check")
def health():
    return {"status": "ok"}
