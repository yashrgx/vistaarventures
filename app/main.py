

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routers import public, admin, forms
from app.database import init_db


app = FastAPI(title="Vistaar Ventures")

# Allow all origins but keep credentials disabled to avoid invalid CORS combos
CORS_ALLOW_ORIGINS = ["*"]
CORS_ALLOW_CREDENTIALS = False

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ALLOW_ORIGINS,
    allow_credentials=CORS_ALLOW_CREDENTIALS,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    """Ensure database tables exist before serving traffic."""
    init_db()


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
