from app.api import endpoints, web
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

# uvicorn main:app --reload
app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), "static")
app.include_router(web.router, tags=["Connection html files"])
app.include_router(endpoints.router, tags=["Connection answer from the server"])
