from fastapi import Request

from app import app, templates


@app.get("/", name="index")
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"title": "Главная"},
    )


@app.get("/about/", name="about")
async def about(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={"title": "О сайте"},
    )