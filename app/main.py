from fastapi import Depends, FastAPI, Form, Query
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import requests
from bs4 import BeautifulSoup

from .database import get_db
from .models import Document

app = FastAPI()

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"query": None, "results": [], "message": None, "error": None},
    )


@app.get("/search", response_class=HTMLResponse)
async def search(
    request: Request,
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    pattern = f"%{q}%"
    results = (
        db.query(Document)
        .filter((Document.title.ilike(pattern)) | (Document.content.ilike(pattern)))
        .order_by(Document.id.desc())
        .all()
    )
    return templates.TemplateResponse(
        request,
        "index.html",
        {"query": q, "results": results, "message": None, "error": None},
    )


@app.post("/crawl", response_class=HTMLResponse)
async def crawl(
    request: Request,
    url: str = Form(...),
    db: Session = Depends(get_db),
):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        error = "Failed to fetch the URL. Please check the address."
        return templates.TemplateResponse(
            request,
            "index.html",
            {"query": None, "results": [], "message": None, "error": error},
        )

    soup = BeautifulSoup(response.text, "html.parser")
    title = soup.title.string.strip() if soup.title and soup.title.string else url
    body_text = " ".join(
        p.get_text(separator=" ", strip=True) for p in soup.find_all("p")
    )
    if not body_text:
        body_text = soup.get_text(separator=" ", strip=True)[:2000]

    doc = Document(title=title, content=body_text)
    db.add(doc)
    db.commit()

    message = f"Saved page '{title}' from {url}."
    return templates.TemplateResponse(
        request,
        "index.html",
        {"query": None, "results": [], "message": message, "error": None},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
