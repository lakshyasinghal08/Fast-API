from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from config.db import conn
from schemas.note import NotesEntity

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def read_items(request: Request):
    newDocs = []

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "newDocs": newDocs
        }
    )


@router.post("/")
async def create_item(request: Request):
    form = await request.form()
    formdict = dict(form)

    # Handle checkbox safely
    formdict["important"] = "important" in formdict

    conn.notes.notes.insert_one(formdict)

    return RedirectResponse(url="/", status_code=303)