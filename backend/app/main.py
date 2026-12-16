from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.app.api.auth import router as auth_router
from backend.app.core.config import settings
from backend.app.database.session import get_db

app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(auth_router)


@app.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))  # fails with an error if the database is unreachable
    return {"status": "ok", "app": settings.app_name, "database": "connected"}
