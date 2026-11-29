from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

html = Jinja2Templates(directory="app/templates")


@router.get("/")
def main_page(request: Request):
    return html.TemplateResponse(request=request, name="index.html")
