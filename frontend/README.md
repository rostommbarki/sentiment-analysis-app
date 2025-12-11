# Market Sentiment Analyzer - Frontend

Application Angular pour visualiser l'analyse des sentiments du marché financier.

## 🚀 Fonctionnalités

- **Dashboard interactif** avec Material Design
- **Résumé du sentiment du marché** en temps réel
- **Analyses d'actualités** avec sentiment par article
- **Graphiques de distribution** des sentiments
- **Tendances émergentes** avec momentum
- **Interface responsive** et professionnelle

## 📋 Prérequis

- Node.js 18+ et npm
- Angular CLI 17+

## 🔧 Installation

1. **Installer les dépendances**
```powershell
cd frontend
npm install
```

2. **Configuration**
Vérifiez que l'URL de l'API backend est correcte dans `src/environments/environment.ts`:
```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000/api/v1'
};
```

## 🎯 Utilisation

### Démarrer l'application en mode développement

```powershell
npm start
```

Ou avec Angular CLI:
```powershell
ng serve
```

L'application sera accessible sur `http://localhost:4200`

### Build de production

```powershell
npm run build
```

Les fichiers seront générés dans le dossier `dist/`

## 📦 Structure du projet

```
frontend/src/app/
├── components/              # Composants UI
│   ├── market-summary/     # Résumé du marché
│   ├── news-sentiment/     # Analyse des actualités
│   ├── sentiment-chart/    # Graphiques
│   └── trends/             # Tendances émergentes
├── core/
│   ├── models/             # Interfaces TypeScript
│   └── services/           # Services HTTP
│       ├── sentiment.service.ts
│       ├── news.service.ts
│       └── trends.service.ts
└── environments/           # Configuration
```

## 🎨 Composants Principaux

### MarketSummaryComponent
Affiche le résumé global du sentiment du marché avec:
- Sentiment global (Positif/Neutre/Négatif)
- Niveau de confiance
- Statistiques détaillées
- Sujets tendance

### NewsSentimentComponent
Liste les actualités avec analyse de sentiment:
- Carte par article avec image
- Badge de sentiment coloré
- Mots-clés et entités financières
- Lien vers l'article source

### SentimentChartComponent
Graphique circulaire de la distribution des sentiments

### TrendsComponent
Tendances émergentes avec:
- Momentum de chaque tendance
- Indicateurs de sentiment
- Barres de progression

## 🛠️ Technologies

- **Angular 17** - Framework
- **Angular Material** - UI Components
- **Chart.js** - Graphiques
- **ng2-charts** - Integration Chart.js
- **RxJS** - Programmation réactive
- **TypeScript** - Langage

## 🎨 Design

- **Material Design** avec thème personnalisé
- **Gradients colorés** pour les en-têtes
- **Responsive design** mobile-friendly
- **Animations** et transitions fluides
- **Dark mode ready** (à implémenter)

## 📡 Services API

### SentimentService
- `analyzText()` - Analyse un texte
- `getMarketSummary()` - Résumé du marché
- `analyzeNews()` - Analyse des actualités
- `analyzeSymbol()` - Sentiment par symbole

### NewsService
- `getFinancialNews()` - Actualités financières
- `getTopHeadlines()` - Gros titres
- `getNewsBySymbol()` - Actualités par symbole

### TrendsService
- `getEmergingTrends()` - Tendances émergentes
- `getMarketIndicators()` - Indicateurs de marché
- `getSentimentDistribution()` - Distribution des sentiments

## 🔄 Workflow de développement

1. Le backend FastAPI doit être démarré
2. Lancez le frontend avec `npm start`
3. Les modifications sont rechargées automatiquement

## 📱 Responsive

L'application est optimisée pour:
- Desktop (1400px+)
- Tablet (768px - 1399px)
- Mobile (< 768px)

## 🚀 Déploiement

### Build de production
```powershell
ng build --configuration production
```

### Serveur de production
Utilisez un serveur web comme:
- nginx
- Apache
- Firebase Hosting
- Netlify
- Vercel

## 🧪 Tests

```powershell
# Tests unitaires
ng test

# Tests e2e
ng e2e
```

## 📄 Licence

Projet éducatif - Usage libre
