from fastapi import APIRouter, HTTPException, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["public"])

# Jinja2 templates configuration (points to app/templates)
templates = Jinja2Templates(directory="app/templates")

PRODUCT_PAGES = {
    "turmeric": "products/turmeric.html",
    "cumin": "products/cumin.html",
    "handicrafts": "products/handicrafts.html",
    "leather-wallets": "products/leather.html",
    "toys": "products/toys.html",
    "custom-sourcing": "products/custom.html",
    "tshirts-clothes": "products/tshirts.html",
    "artificial-jewellery": "products/jewellery.html",
}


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
    submitted = request.query_params.get("submitted") == "true"
    product_hint = request.query_params.get("product", "")
    return templates.TemplateResponse(
        "contact.html",
        {"request": request, "submitted": submitted, "product_hint": product_hint},
    )


@router.get("/about-us", response_class=HTMLResponse, name="about")
async def about(request: Request):
    """
    Public about page.
    """
    return templates.TemplateResponse("about.html", {"request": request})


@router.get("/products/{slug}", response_class=HTMLResponse, name="product-detail")
async def product_detail(slug: str, request: Request):
    """
    Static product detail pages mapped from a friendly slug.
    """
    template_name = PRODUCT_PAGES.get(slug)
    if not template_name:
        raise HTTPException(status_code=404, detail="Product not found")

    return templates.TemplateResponse(
        template_name,
        {"request": request, "product_slug": slug},
    )
