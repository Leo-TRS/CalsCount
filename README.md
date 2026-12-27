# CalsCount

App personnelle pour compter mes calories et mes macros, façon MyFitnessPal.

> En cours de développement : base de données et API.

## Fonctionnalités prévues

- Repas : calories, protéines, glucides, lipides, fibres
- Sport : séances et pas
- Dashboard de suivi
- Analyse et conseils par une IA locale

## Stack

Python, FastAPI, SQLite, HTML/CSS/JS, Ollama

## Architecture

```
Navigateur (HTML/CSS/JS) → API FastAPI → SQLite
                                └──────→ LM studio (IA locale)
```

```
.
├── README.md
└── serveur/
    ├── main.py   # API FastAPI
    └── db.py     # Base SQLite : tables repas et aliments
```

## Lancer le serveur

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install "fastapi[standard]"
fastapi dev serveur/main.py
```


