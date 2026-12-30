# Planificateur de rééquilibrage BIXI

[Read in English](README.md)

Système qui prévoit quelles stations BIXI seront vides ou pleines, puis planifie les tournées de camions pour y remédier.

**Démo :** [console](https://bixi-rebalancing-planner.pages.dev) · [documentation de l'API](https://bixi-rebalancing-api.vercel.app/docs)

**État :** squelette. Le plan affiché est fictif ; le vrai solveur arrive à l'étape suivante.

## Lancer le projet

Il faut [uv](https://docs.astral.sh/uv/) et Node 22.12 ou plus récent.

Service, dans un premier terminal :

```bash
cd service
uv run uvicorn main:app --reload
```

Console, dans un second terminal :

```bash
cd console
echo "VITE_API_BASE_URL=http://localhost:8000" > .env.development
npm install
npm run dev
```

La console s'ouvre à http://localhost:5173 et la documentation de l'API à http://localhost:8000/docs.

## Tester

```bash
cd service && uv run pytest
cd console && npm test
```

## Réglages

Ces deux adresses ne sont pas secrètes et s'écrivent sans barre oblique finale.

| Variable | Où | Rôle |
|---|---|---|
| `ALLOWED_ORIGIN` | Service | Adresse de la console autorisée à appeler l'API (par défaut `http://localhost:5173`) |
| `VITE_API_BASE_URL` | Console | Adresse de l'API, obligatoire pour construire la version en ligne |

## Organisation

| Dossier | Rôle |
|---|---|
| `service/` | API REST et outils MCP (Python, FastAPI) |
| `console/` | Interface web (React, TypeScript) |
| `pipeline/` | Traitement des trajets et prévision, hors ligne |

## Mentions

Projet étudiant indépendant, non affilié à BIXI Montréal. Données : BIXI Montréal (CC-BY 4.0). Code sous licence MIT.
