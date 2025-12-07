from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["public"])

# Jinja2 templates configuration (points to app/templates)
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse, name="home")
async def home(request: Request):
    """
    Public home page.
    """
    return templates.TemplateResponse("home.html", {"request": request})


@router.get("/products", response_class=HTMLResponse, name="products")
async def products(request: Request):
    """
    Public products page.
    """
    return templates.TemplateResponse("products.html", {"request": request})


@router.get("/contact-us", response_class=HTMLResponse, name="contact")
async def contact(request: Request):
    """
    Public contact page.
    """
    return templates.TemplateResponse("contact.html", {"request": request})


@router.get("/about-us", response_class=HTMLResponse, name="about")
async def about(request: Request):
    """
    Public about page.
    """
    return templates.TemplateResponse("about.html", {"request": request})