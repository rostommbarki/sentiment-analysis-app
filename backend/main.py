"""
Application FastAPI pour l'analyse des sentiments du marché financier
Permet d'automatiser l'analyse des sentiments à partir de sources d'actualités
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn

from app.routers import sentiment, news, trends
from app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestion du cycle de vie de l'application"""
    # Initialisation au démarrage
    print("\n" + "="*60)
    print("🚀 Démarrage de l'application Market Sentiment Analyzer")
    print(f"Version: {settings.VERSION}")
    print(f"API URL: http://localhost:8000")
    print(f"Documentation: http://localhost:8000/docs")
    print(f"CORS Origins: {settings.ALLOWED_ORIGINS}")
    print("="*60 + "\n")
    yield
    # Nettoyage à l'arrêt
    print("\n🛑 Arrêt de l'application")


app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API d'analyse des sentiments du marché financier avec IA",
    version=settings.VERSION,
    lifespan=lifespan
)

# Configuration CORS pour Angular
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclusion des routers
app.include_router(sentiment.router, prefix="/api/v1/sentiment", tags=["Sentiment Analysis"])
app.include_router(news.router, prefix="/api/v1/news", tags=["News"])
app.include_router(trends.router, prefix="/api/v1/trends", tags=["Market Trends"])


@app.get("/")
async def root():
    """Endpoint racine"""
    return {
        "message": "Market Sentiment Analyzer API",
        "version": settings.VERSION,
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Vérification de santé de l'API"""
    return {
        "status": "healthy",
        "service": "Market Sentiment Analyzer"
    }


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
