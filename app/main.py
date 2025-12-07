

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routers import public, admin, forms


app = FastAPI(title="Vistaar Ventures")


# Basic CORS setup (safe default; adjust origins later if needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Serve static files (CSS, JS, images)
app.mount("/static", StaticFiles(directory="app/static"), name="static")


# Include routers
app.include_router(public.router)
app.include_router(forms.router)
app.include_router(admin.router, prefix="/admin")


@app.get("/health", tags=["system"])
async def health_check() -> dict:
    """Simple endpoint to verify that the app is running."""
    return {"status": "ok"}