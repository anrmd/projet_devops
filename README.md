# Des dingueries

Application de partage de « dingueries » : des citations folles ou marquantes entendues autour de nous.

Projet DevOps, Polytech 4A. En cours de développement : l'API permet pour l'instant de créer un compte, de se connecter et d'ajouter une dinguerie.

## Personnes

- Gaspard Buisson
- Arthur Normand

## Technologies

- **API** : Python 3.15, FastAPI, SQLModel
- **Base de données** : PostgreSQL 17
- **Conteneurs** : Docker Compose
- **CI** : GitHub Actions (flake8 et pytest)

## Lancer le projet

Prérequis : Docker avec Docker Compose.

1. Copier `.env.example` en `.env`, puis remplacer les valeurs de `POSTGRES_PASSWORD` et `JWT_SECRET` :

   ```
   cp .env.example .env
   ```

2. Démarrer l'API et la base :

   ```
   docker compose up --build
   ```

3. Ouvrir la documentation interactive de l'API : <http://localhost:8000/docs>

Les tables sont créées au démarrage. Pour arrêter :

```
docker compose down      # conserve les données
docker compose down -v   # supprime aussi les données
```

`create_tables.py` ne modifie pas les tables existantes. Après un changement dans `models.py`, il faut repartir d'une base vide avec `docker compose down -v`.

## Variables d'environnement

| Variable | Rôle | Obligatoire |
|---|---|---|
| `POSTGRES_PASSWORD` | Mot de passe de la base (lettres et chiffres) | Oui |
| `JWT_SECRET` | Clé de signature des tokens (32 caractères minimum) | Oui |
| `POSTGRES_USER` | Utilisateur de la base | Non, `dingueries` par défaut |
| `POSTGRES_DB` | Nom de la base | Non, `dingueries` par défaut |
| `DATABASE_URL` | Base utilisée par l'API hors Docker. Compose définit la sienne | Pour les tests |
| `TEST_DATABASE_URL` | Base utilisée par les tests | Pour les tests |

## Lancer les tests

Prérequis : Python 3.13 ou plus, et le fichier `.env` créé à l'étape précédente.

> [!WARNING]
> Les tests suppriment toutes les tables de `TEST_DATABASE_URL`. Ne jamais y mettre une base contenant de vraies données.

1. Démarrer une base jetable :

   ```
   docker run --rm -d --name dingueries_test -e POSTGRES_USER=test -e POSTGRES_PASSWORD=test -p 5433:5432 postgres:17
   ```

2. Installer les dépendances, de préférence dans un environnement virtuel, et lancer les tests :

   ```
   cd backend
   pip install -r requirements.txt
   python -m pytest
   ```

3. Arrêter la base jetable, qui est alors supprimée :

   ```
   docker stop dingueries_test
   ```

Les tests tournent aussi automatiquement à chaque pull request vers `main`.

## Organisation du dépôt

```
.github/workflows/   CI
backend/
  app/
    routes/          Routes de l'API
    services/        Mots de passe et tokens
    dao/             Accès à la base
    schema/          Données reçues par l'API
    models.py        Tables de la base
  test/              Tests unitaires
docker-compose.yml   API et PostgreSQL
```
