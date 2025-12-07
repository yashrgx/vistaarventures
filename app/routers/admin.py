from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["admin"])

# Admin templates share the same base directory for now
templates = Jinja2Templates(directory="app/templates")


@router.get("/login", response_class=HTMLResponse, name="admin-login")
async def admin_login(request: Request):
    """
    Admin login page (placeholder for now).
    """
    return templates.TemplateResponse("admin/login.html", {"request": request})


@router.get("/dashboard", response_class=HTMLResponse, name="admin-dashboard")
async def admin_dashboard(request: Request):
    """
    Admin dashboard placeholder.

    We will protect this route with authentication later.
    """
    return templates.TemplateResponse("admin/dashboard.html", {"request": request})


@router.get("/products", response_class=HTMLResponse, name="admin-products")
async def admin_products(request: Request):
    """
    Admin products management placeholder.
    """
    return templates.TemplateResponse("admin/admin_products.html", {"request": request})


@router.get("/enquiries", response_class=HTMLResponse, name="admin-enquiries")
async def admin_enquiries(request: Request):
    """
    Admin enquiries list placeholder.
    """
    return templates.TemplateResponse("admin/admin_enquiries.html", {"request": request})