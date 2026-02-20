from fastapi import FastAPI
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

from app.routes.documents import router as documents_router
from app.database import engine
from app.models.document import Base

load_dotenv()

Base.metadata.create_all(bind=engine)

class Settings(BaseSettings):
    app_name: str = "Insightdesk"
    debug: bool = True

    class config:
        env_file = ".env"


settings = Settings()

app = FastAPI(
    title=settings.app_name,
    description="API intelligente de classification et d'analyse de document PDF",
    version="1.0.0"
)

app.include_router(documents_router)

@app.get("/")
def root():
    return {"message": f"Bienvenu sur {settings.app_name}"}

@app.get("/health")
def health():
    return {"status": "ok"}