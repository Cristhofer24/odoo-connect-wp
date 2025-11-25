from fastapi import FastAPI
from app.config import settings
from routers.lead_router import router as lead_router

app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION
)

# Incluir routers
app.include_router(lead_router)

@app.get("/")
def read_root():
    return {
        "message": "Bridge ODOO is running",
        "version": settings.API_VERSION,
        "docs": "/docs"
    }