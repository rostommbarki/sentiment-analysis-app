# 📊 Market Sentiment Analyzer

Système professionnel d'analyse automatique des sentiments du marché financier utilisant l'intelligence artificielle (FinBERT) pour identifier les tendances émergentes à partir des actualités financières.

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green)
![Angular](https://img.shields.io/badge/Angular-17-red)
![FinBERT](https://img.shields.io/badge/AI-FinBERT-purple)

## 🎯 Objectif du Projet

Développer un simulateur de salle de marché permettant d'automatiser l'analyse des sentiments du marché à partir de sources d'actualités financières, aidant ainsi à identifier les tendances émergentes pour les traders et investisseurs.

## ✨ Fonctionnalités Principales

### Backend (FastAPI + IA)
- 🤖 **Analyse de sentiment IA** avec FinBERT (modèle spécialisé finance)
- 📰 **Récupération d'actualités** en temps réel
- 📈 **Détection de tendances** émergentes
- 📊 **Indicateurs de marché** basés sur les sentiments
- 🔍 **Analyse par symbole** boursier (AAPL, MSFT, etc.)
- ⚡ **API REST** complète et documentée

### Frontend (Angular + Material Design)
- 🎨 **Interface professionnelle** avec Material Design
- 📱 **Responsive design** (Desktop, Tablet, Mobile)
- 📊 **Tableaux de bord** interactifs
- 📉 **Graphiques dynamiques** avec Chart.js
- 🔄 **Mise à jour en temps réel**
- 🎯 **Navigation intuitive**

## 🏗️ Architecture

```
analyse/
├── backend/                 # API FastAPI
│   ├── app/
│   │   ├── core/           # Configuration
│   │   ├── models/         # Modèles Pydantic
│   │   ├── routers/        # Endpoints API
│   │   └── services/       # Logique métier + IA
│   ├── main.py
│   └── requirements.txt
│
└── frontend/               # Application Angular
    ├── src/
    │   ├── app/
    │   │   ├── components/ # Composants UI
    │   │   ├── core/       # Services & Models
    │   │   └── environments/
    │   └── index.html
    └── package.json
```

## 🚀 Installation et Démarrage

### Prérequis
- Python 3.9+
- Node.js 18+
- npm ou yarn
- Git

### 1️⃣ Backend FastAPI

```powershell
# Naviguer vers le dossier backend
cd backend

# Créer un environnement virtuel
python -m venv venv
.\venv\Scripts\Activate.ps1

# Installer les dépendances
pip install -r requirements.txt

# Copier le fichier de configuration
cp .env.example .env
# (Optionnel: Ajouter vos clés API dans .env)

# Démarrer le serveur
python main.py
```

Le backend sera accessible sur **http://localhost:8000**
- Documentation API: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 2️⃣ Frontend Angular

```powershell
# Ouvrir un nouveau terminal
cd frontend

# Installer les dépendances
npm install

# Démarrer l'application
npm start
```

L'application sera accessible sur **http://localhost:4200**

## 🤖 Modèle IA - FinBERT

Le système utilise **FinBERT** (`ProsusAI/finbert`), un modèle BERT pré-entraîné spécifiquement pour l'analyse de sentiment financier.

### Avantages :
- ✅ Compréhension du jargon financier
- ✅ Haute précision sur textes boursiers
- ✅ Classification : Positif, Neutre, Négatif
- ✅ Scores de confiance détaillés

### Utilisation :
```python
from app.services.sentiment_analyzer import sentiment_analyzer

# Analyser un texte
result = sentiment_analyzer.analyze_text("Apple stock surges on strong earnings")
# result: SentimentScore(label="positive", score=0.95)
```

## 📡 API Endpoints

### Sentiment Analysis
```
POST   /api/v1/sentiment/analyze          # Analyser un texte
GET    /api/v1/sentiment/market-summary   # Résumé du marché
GET    /api/v1/sentiment/analyze-news     # Analyser les actualités
GET    /api/v1/sentiment/symbol/{symbol}  # Sentiment par symbole
```

### News
```
GET    /api/v1/news/financial              # Actualités financières
GET    /api/v1/news/headlines              # Gros titres
GET    /api/v1/news/symbol/{symbol}        # Actualités par symbole
```

### Trends
```
GET    /api/v1/trends/emerging             # Tendances émergentes
GET    /api/v1/trends/indicators           # Indicateurs de marché
GET    /api/v1/trends/sentiment-distribution  # Distribution
```

## 🎨 Captures d'écran

### Dashboard Principal
- Résumé du sentiment global du marché
- Graphique de distribution des sentiments
- Tendances émergentes avec momentum
- Analyses détaillées des actualités

### Composants
- **Market Summary** : Vue d'ensemble avec statistiques
- **Sentiment Chart** : Graphique circulaire
- **Trends** : Liste des tendances avec barres de progression
- **News Sentiment** : Grille d'articles avec badges de sentiment

## 🛠️ Technologies Utilisées

### Backend
- **FastAPI** - Framework web moderne et performant
- **Transformers (Hugging Face)** - Modèles NLP
- **FinBERT** - Analyse de sentiment financier
- **Pydantic** - Validation de données
- **aiohttp** - Requêtes HTTP asynchrones
- **Uvicorn** - Serveur ASGI

### Frontend
- **Angular 17** - Framework JavaScript
- **Angular Material** - Composants UI
- **Chart.js** - Bibliothèque de graphiques
- **ng2-charts** - Intégration Chart.js
- **RxJS** - Programmation réactive
- **TypeScript** - Typage statique

## 📊 Exemples d'Utilisation

### Analyser le sentiment d'un texte
```typescript
// Frontend Angular
this.sentimentService.analyzText({ text: "Tesla reports record profits" })
  .subscribe(result => {
    console.log(result.sentiment); // { label: "positive", score: 0.92 }
  });
```

### Obtenir le résumé du marché
```typescript
this.sentimentService.getMarketSummary()
  .subscribe(summary => {
    console.log(summary.overall_sentiment); // "positive"
    console.log(summary.confidence); // 0.85
    console.log(summary.trending_topics); // ["stock", "earnings", "growth"]
  });
```

### Analyser les tendances
```typescript
this.trendsService.getEmergingTrends('24h', 5)
  .subscribe(trends => {
    trends.forEach(trend => {
      console.log(`${trend.topic}: ${trend.momentum}`);
    });
  });
```

## 🔒 Configuration

### Variables d'environnement (Backend)
Créez un fichier `.env` dans le dossier `backend/` :

```env
# API Keys (optionnel pour la démo)
NEWS_API_KEY=your_key_here
ALPHA_VANTAGE_API_KEY=your_key_here

# Configuration
PROJECT_NAME=Market Sentiment Analyzer
VERSION=1.0.0
DATABASE_URL=sqlite:///./market_sentiment.db
CACHE_EXPIRATION=300
```

### Configuration API (Frontend)
Modifiez `frontend/src/environments/environment.ts` si nécessaire :

```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000/api/v1'
};
```

## 📈 Performance

- ⚡ Analyse de sentiment : **~100-200ms** par texte
- 📦 Traitement batch : **10-20 articles en ~2-3s**
- 🔄 Cache intégré pour optimiser les requêtes répétées
- 💾 Support SQLite pour l'historique (optionnel)

## 🧪 Tests

### Backend
```powershell
cd backend
pytest
```

### Frontend
```powershell
cd frontend
ng test
```

## 📦 Build de Production

### Backend
```powershell
# Utiliser gunicorn pour la production
pip install gunicorn
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend
```powershell
cd frontend
ng build --configuration production
# Les fichiers seront dans dist/
```

## 🔧 Troubleshooting

### Le modèle FinBERT ne se charge pas
```powershell
# Télécharger manuellement le modèle
python -c "from transformers import pipeline; pipeline('sentiment-analysis', model='ProsusAI/finbert')"
```

### CORS errors
Vérifiez que le backend autorise `http://localhost:4200` dans `backend/app/core/config.py`

### Port déjà utilisé
```powershell
# Backend sur un autre port
uvicorn main:app --port 8001

# Frontend sur un autre port
ng serve --port 4201
```

## 🤝 Contribution

Ce projet est développé à des fins éducatives pour un simulateur de salle de marché.

### Améliorations possibles :
- [ ] Authentification utilisateur
- [ ] Historique des analyses
- [ ] Alertes en temps réel
- [ ] Support multi-langues
- [ ] Mode dark
- [ ] Export PDF des rapports
- [ ] WebSocket pour les mises à jour live
- [ ] Support de plus de sources d'actualités

## 📄 Licence

Projet éducatif - Usage libre pour apprentissage

## 👨‍💻 Support

Pour toute question :
- Consultez la documentation API : http://localhost:8000/docs
- Lisez les README dans chaque dossier (backend/, frontend/)

## 🎓 Contexte Pédagogique

Ce projet fait partie d'un simulateur de salle de marché destiné à :
- Former les nouveaux traders
- Permettre aux professionnels de s'exercer
- Comprendre les mécanismes de trading
- Analyser les sentiments du marché en temps réel

---

**Développé avec ❤️ pour l'analyse des marchés financiers**
