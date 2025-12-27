from fastapi import FastAPI, UploadFile, File, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import os
import shutil

from app.resume_parser import extract_text_from_pdf
from app.scorer import score_resumes

app = FastAPI(title="AI Resume Screening Web App")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

@app.post("/screen-web", response_class=HTMLResponse)
async def screen_web(
    request: Request,
    job_description: str = Form(...),
    resumes: list[UploadFile] = File(...)
):
    resume_texts = {}

    for resume in resumes:
        file_path = os.path.join(UPLOAD_DIR, resume.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(resume.file, buffer)

        text = extract_text_from_pdf(file_path)
        resume_texts[resume.filename] = text

    results = score_resumes(job_description, resume_texts)

    return templates.TemplateResponse(
        "results.html",
        {
            "request": request,
            "results": results
        }
    )
