"""
Configuration centrale de l'application
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Paramètres de configuration de l'application"""
    
    PROJECT_NAME: str = "Market Sentiment Analyzer"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:4200",
        "http://localhost:4201",
        "http://127.0.0.1:4200"
    ]
    
    # News API Configuration
    NEWS_API_KEY: str = ""
    NEWS_API_BASE_URL: str = "https://newsapi.org/v2"
    
    # Alpha Vantage API (alternative pour les actualités financières)
    ALPHA_VANTAGE_API_KEY: str = ""
    
    # Sentiment Analysis - Using FinBERT for financial text analysis
    SENTIMENT_MODEL: str = "ProsusAI/finbert"
    SENTIMENT_THRESHOLD_POSITIVE: float = 0.7
    SENTIMENT_THRESHOLD_NEGATIVE: float = 0.7
    
    # Cache settings
    CACHE_EXPIRATION: int = 300  # 5 minutes
    
    # Database (optionnel pour stocker l'historique)
    DATABASE_URL: str = "sqlite:///./market_sentiment.db"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
