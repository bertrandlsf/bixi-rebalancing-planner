# Planificateur de rééquilibrage BIXI

[Read in English](README.md)

Prévoit quelles stations BIXI seront vides ou pleines et planifie les tournées de camions, pour les équipes de vélopartage.

**Essayer :** [console](https://bixi-rebalancing-planner.pages.dev) · [documentation de l'API](https://bixi-rebalancing-api.vercel.app/docs)<br>
**État :** un premier planificateur de tournées fonctionne et est testé, pour un ou plusieurs camions ; la démo en ligne montre encore un plan fictif pendant la construction du solveur<br>
**Construit avec :** Python, FastAPI, MCP, React, TypeScript, Leaflet

![La console : une carte de Montréal avec la tournée d'un camion, et la liste de ses arrêts. Le plan affiché est fictif.](docs/images/console.png)

## Une station pleine est aussi inutile qu'une station vide

À une station vide, on ne trouve pas de vélo. À une station pleine, on ne trouve pas de place pour rendre le sien. Les vélos s'accumulent à certains endroits pendant qu'il en manque ailleurs : l'équipe qui les déplace doit donc décider où envoyer chaque camion, et dans quel ordre.

## La station la plus proche n'est pas toujours le premier arrêt

Voici un des tests du projet. Un camion de 20 places quitte le dépôt vide. Chaque arrêt prend 3 minutes, plus 1 minute par vélo.

| Station | Minutes depuis le dépôt | Besoin |
|---|---|---|
| 1 | 6 | prendre 7 vélos |
| 2 | 2 | déposer 5 vélos |
| 3 | 9 | prendre 4 vélos |

La station 2 est la plus proche, mais elle attend des vélos et le camion n'en a aucun. Le planificateur choisit la station la plus proche que le camion peut aider :

| Arrêt | Arrivée | Vélos à bord ensuite |
|---|---|---|
| Station 1 | minute 6 | 7 |
| Station 3 | minute 19 | 11 |
| Station 2 | minute 30 | 6 |

Le camion est de retour au dépôt à la minute 40. Si le quart ne dure que 39 minutes, le planificateur retire la station 2, car le camion rentrerait trop tard.

## Les visiteurs et les assistants IA passent par la même porte

![La console appelle l'API REST et les assistants IA appellent l'outil MCP ; les deux passent par la couche application, qui utilise les règles de planification et les données des stations.](docs/images/architecture.fr.svg)

La console web appelle l'API REST, les assistants IA appellent l'outil MCP, et les deux atteignent le planificateur par `application/`.

| Dossier | Rôle |
|---|---|
| `service/api/` | Adresses REST, réponses et messages d'erreur |
| `service/mcp_tools/` | Outil en lecture seule pour les assistants IA |
| `service/application/` | Une fonction par action, avec les limites sur chaque entrée |
| `service/domain/` | Besoins des stations, temps de trajet et tournées, sans accès au réseau ni aux fichiers |
| `service/adapters/` | D'où viennent les données des stations |
| `console/` | Page web avec la carte et la liste des arrêts |
| `pipeline/` | Traitement des trajets et prévision, hors ligne ; ses étapes restent à écrire |

## Chaque choix a un prix

- **Une seule couche application partagée** plutôt que de laisser l'API et l'outil MCP appeler directement le planificateur : une limite, comme 4 camions au plus, ne peut pas être contournée par l'un des deux. Cela fait une couche de plus à lire.
- **Un camion répond à tout le besoin d'une station ou la saute**, plutôt que de déplacer une partie des vélos : le solveur à venir suivra la même règle, pour que les deux se comparent équitablement. Certains vélos qui auraient pu bouger restent sur place.
- **Un serveur MCP sans session en mémoire** plutôt qu'un serveur qui se souvient de chaque client : n'importe quelle copie du service peut répondre à n'importe quelle demande. Chaque demande doit contenir tout ce qu'il faut.

## Lancer le projet

Il faut [Git](https://git-scm.com/), [uv](https://docs.astral.sh/uv/) (il installe Python 3.12 au besoin) et [Node](https://nodejs.org/) 22.12 ou plus récent.

Obtenir le projet :

```bash
git clone https://github.com/bertrandlsf/bixi-rebalancing-planner
cd bixi-rebalancing-planner
```

Démarrer le service, dans un premier terminal :

```bash
cd service
uv run uvicorn main:app --reload
```

Démarrer la console, dans un second terminal ouvert dans le dossier du projet :

```bash
cd console
echo "VITE_API_BASE_URL=http://localhost:8000" > .env.development
npm install
npm run dev
```

Ouvrir http://localhost:5173 : une carte de Montréal montre une tournée de quatre stations fictives, et la liste des arrêts est en dessous. L'interface est en français pour l'instant.

## Réglages

Ces deux adresses ne sont pas secrètes. Elles s'écrivent sans barre oblique finale.

| Variable | Où | Rôle |
|---|---|---|
| `ALLOWED_ORIGIN` | Service | Adresse de la console autorisée à appeler l'API, `http://localhost:5173` par défaut |
| `VITE_API_BASE_URL` | Console | Adresse de l'API, obligatoire pour construire la version en ligne |

## API

| Méthode | Chemin | Rôle |
|---|---|---|
| GET | `/api/v1/health` | Indique si le service fonctionne, et sa version |
| POST | `/api/v1/plans` | Renvoie un plan : tournées, arrêts, vélos déplacés et distance |
| MCP | `/mcp` | Outil `plan_rebalancing`, avec les mêmes entrées et limites que `/api/v1/plans` |

Pour essayer chaque entrée, ouvrir http://localhost:8000/docs pendant que le service tourne. Pour brancher un assistant IA qui accepte les serveurs MCP par HTTP, lui donner l'adresse http://localhost:8000/mcp.

## Tester

Le service, depuis le dossier du projet :

```bash
cd service
uv run pytest
```

La console, depuis le dossier du projet :

```bash
cd console
npm test
```

Il y a 51 tests pour le service et 2 pour la console. Chaque demande de fusion lance aussi les contrôles de style, une recherche de vulnérabilités connues et de secrets publiés par erreur, et la construction de l'image Docker.

## Où en est le projet

**Marche aujourd'hui :** le nombre de vélos à déplacer à chaque station, les temps de trajet, les tournées d'un ou plusieurs camions dans la durée d'un quart, ainsi que la console, l'API REST et l'outil MCP, en ligne avec un plan fictif.

**Ensuite :** le solveur optimisé, les données en direct des stations BIXI, puis une prévision bâtie sur plusieurs années de trajets publics.

## Crédits

Réalisé par [Bertrand Li Sui Fong](https://github.com/bertrandlsf). Projet étudiant indépendant, non affilié à BIXI Montréal. Données : BIXI Montréal (CC-BY 4.0). Carte : © [contributeurs d'OpenStreetMap](https://www.openstreetmap.org/copyright). Code sous [licence MIT](LICENSE).
