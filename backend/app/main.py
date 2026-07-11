import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api import contact, demo
from app.settings import settings
from app.core.exceptions import DatabaseUnavailableError
from app.database import db

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.PROJECT_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(demo.router)
app.include_router(contact.router)


@app.on_event("startup")
async def startup_db_client():
    try:
        db.client.admin.command("ping")
        logger.info("MongoDB connection successful on startup.")
    except Exception as e:
        logger.exception("MongoDB connection failed on startup: %s", e)

@app.exception_handler(DatabaseUnavailableError)
async def database_unavailable_handler(request: Request, exc: DatabaseUnavailableError):
    return JSONResponse(
        status_code=503,
        content={"success": False, "message": "Database temporarily unavailable. Please try again later."}
    )


@app.get("/")
def health_check():
    """Health check endpoint."""
    return {
        "status": "Backend Running",
        "project": settings.PROJECT_NAME,
    }
