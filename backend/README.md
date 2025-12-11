# Market Sentiment Analyzer - Backend

API FastAPI pour l'analyse automatique des sentiments du marché financier à l'aide de l'intelligence artificielle.

## 🚀 Fonctionnalités

- **Analyse de sentiment IA** : Utilise FinBERT, un modèle pré-entraîné spécialisé dans l'analyse de textes financiers
- **Actualités en temps réel** : Récupération automatique d'actualités financières
- **Détection de tendances** : Identification des tendances émergentes du marché
- **Indicateurs de marché** : Génération d'indicateurs basés sur les sentiments
- **API RESTful** : Interface complète et documentée

## 📋 Prérequis

- Python 3.9 ou supérieur
- pip (gestionnaire de paquets Python)

## 🔧 Installation

1. **Cloner le projet**
```bash
cd backend
```

2. **Créer un environnement virtuel**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. **Installer les dépendances**
```powershell
pip install -r requirements.txt
```

4. **Configuration**
```powershell
cp .env.example .env
```
Éditez le fichier `.env` et ajoutez vos clés API (optionnel pour la démo).

## 🎯 Utilisation

### Démarrer le serveur

```powershell
python main.py
```

Ou avec uvicorn directement :
```powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Le serveur démarre sur `http://localhost:8000`

### Documentation API

Une fois le serveur démarré :
- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

## 📡 Endpoints Principaux

### Analyse de Sentiment

- `POST /api/v1/sentiment/analyze` - Analyse un texte donné
- `GET /api/v1/sentiment/market-summary` - Résumé du sentiment du marché
- `GET /api/v1/sentiment/analyze-news` - Analyse plusieurs articles
- `GET /api/v1/sentiment/symbol/{symbol}` - Sentiment pour un symbole boursier

### Actualités

- `GET /api/v1/news/financial` - Récupère les actualités financières
- `GET /api/v1/news/headlines` - Gros titres d'actualités
- `GET /api/v1/news/symbol/{symbol}` - Actualités pour un symbole

### Tendances

- `GET /api/v1/trends/emerging` - Tendances émergentes
- `GET /api/v1/trends/indicators` - Indicateurs de marché
- `GET /api/v1/trends/sentiment-distribution` - Distribution des sentiments

## 🤖 Modèle IA

Le système utilise **FinBERT** (`ProsusAI/finbert`), un modèle BERT pré-entraîné et affiné sur un corpus financier pour l'analyse de sentiment spécifique au domaine financier.

### Avantages de FinBERT :
- Compréhension du langage financier
- Précision élevée sur les textes boursiers
- Classification : positif, négatif, neutre

## 📊 Architecture

```
backend/
├── app/
│   ├── core/           # Configuration
│   ├── models/         # Modèles Pydantic
│   ├── routers/        # Endpoints API
│   └── services/       # Logique métier
│       ├── sentiment_analyzer.py  # IA d'analyse
│       └── news_service.py        # Service actualités
├── main.py            # Point d'entrée
└── requirements.txt   # Dépendances
```

## 🔑 Variables d'Environnement

| Variable | Description | Requis |
|----------|-------------|---------|
| `NEWS_API_KEY` | Clé API NewsAPI.org | Non* |
| `ALPHA_VANTAGE_API_KEY` | Clé Alpha Vantage | Non* |
| `SENTIMENT_MODEL` | Modèle FinBERT | Oui |

*Le système fonctionne avec des données de démonstration sans clés API

## 🧪 Tests

```powershell
pytest
```

## 📝 Exemple d'utilisation

```python
import requests

# Analyser le sentiment d'un texte
response = requests.post(
    "http://localhost:8000/api/v1/sentiment/analyze",
    json={"text": "Apple stock surges on strong earnings report"}
)
print(response.json())

# Obtenir le résumé du marché
summary = requests.get(
    "http://localhost:8000/api/v1/sentiment/market-summary"
)
print(summary.json())
```

## 🛠️ Technologies

- **FastAPI** : Framework web moderne et performant
- **Transformers** : Bibliothèque Hugging Face pour l'IA
- **FinBERT** : Modèle NLP spécialisé finance
- **Pydantic** : Validation de données
- **aiohttp** : Requêtes HTTP asynchrones

## 📈 Performance

- Analyse de sentiment : ~100-200ms par texte
- Traitement batch : 10-20 articles en ~2-3s
- Cache intégré pour optimiser les requêtes

## 🔒 Sécurité

- CORS configuré pour Angular frontend
- Validation des entrées avec Pydantic
- Rate limiting recommandé en production

## 📄 Licence

Projet éducatif - Usage libre

## 👥 Support

Pour toute question ou problème, consultez la documentation Swagger UI.
