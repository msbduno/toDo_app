# Django REST API --- Todos et Notes

## Présentation

Ce projet est une API REST construite avec Django et Django REST
Framework.\
Elle permet de gérer des *Todos* et des *Notes* avec des opérations CRUD
simples.

## Installation

Télécharge une copie du projet depuis GitHub.
``` bash
git clone https://github.com/msbduno/toDo_app.git
```

Entre dans le dossier du projet.

Crée un environnement virtuel isolé pour installer les dépendances du
projet.

``` bash
python3 -m venv .venv
```

Active l'environnement virtuel pour utiliser les packages installés dans
`.venv`.

``` bash
source .venv/bin/activate
```

Installe toutes les dépendances nécessaires listées dans le fichier
`requirements.txt`.

``` bash
pip install -r requirements.txt
```

Crée et met à jour la base de données à partir des migrations Django.

``` bash
python manage.py migrate
```

Lance le serveur de développement Django.\
``` bash
python manage.py runserver
```

Le projet sera accessible à l'adresse : http://127.0.0.1:8000/api


## Endpoints Principaux

### Todos

-   GET `/api/todos/`
-   POST `/api/todos/`
-   GET `/api/todos/<id>/`
-   PUT `/api/todos/<id>/`
-   PATCH `/api/todos/<id>/`
-   DELETE `/api/todos/<id>/`

### Notes

-   GET `/api/notes/`
-   POST `/api/notes/`
-   GET `/api/notes/<id>/`
-   PUT `/api/notes/<id>/`
-   PATCH `/api/notes/<id>/`
-   DELETE `/api/notes/<id>/`

## Postman

Une collection Postman est incluse dans le fichier :

`Postman Collection Django Architecture.json`
[Uploading Postman Collection Django Architecture.json…]()



Assurez-vous que le serveur Django est lancé avant d'utiliserPostman.
Le projet utilise SQLite par défaut.
