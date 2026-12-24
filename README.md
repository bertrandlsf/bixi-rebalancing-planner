# Planificateur de rééquilibrage BIXI

Système qui prévoit quelles stations BIXI seront vides ou pleines, puis planifie les tournées de camions pour y remédier.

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

## Organisation

| Dossier | Rôle |
|---|---|
| `service/` | API REST et outils MCP (Python, FastAPI) |
| `console/` | Interface web (React, TypeScript) |
| `pipeline/` | Traitement des trajets et prévision, hors ligne |

## Mentions

Projet étudiant indépendant, non affilié à BIXI Montréal. Données : BIXI Montréal (CC-BY 4.0). Code sous licence MIT.
