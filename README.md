# Automated OPC Data Pipeline & Monitoring System

Projet portfolio inspiré de la maquette Future BDD OPC. Cette première version (MVP) génère des rapports Excel fictifs pour les 8 TOARC, extrait les feuilles de suivi des fronts, contrôle les données, calcule des KPI et charge les lignes valides dans PostgreSQL.

**Important :** les données sont synthétiques et ne représentent pas l'avancement réel du chantier LGV Kénitra–Marrakech.

## Architecture

Excel -> Python/Pandas (Extract, Validate, Transform) -> PostgreSQL -> rapport Excel de contrôle.

## Prérequis

- Python 3.10+
- Docker Desktop avec Docker Compose
- Git

## Installation sous Windows / PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
docker compose up -d
```

Modifiez `.env` si vous changez les identifiants PostgreSQL. Ne publiez jamais `.env`.

## Générer les fichiers Excel de démonstration

```powershell
python -m src.generate_data
```

Les rapports sont créés dans `data/raw/<TOARC>/`.

## Lancer le pipeline

```powershell
python -m src.pipeline
```

Le pipeline lit les rapports, contrôle les lignes, calcule l'avancement et les écarts, charge les lignes valides dans PostgreSQL et génère un rapport Excel dans `reports/excel/`.

## Lancer les tests

```powershell
pytest -q
```

## Périmètre actuel et prochaines étapes

Le MVP couvre le suivi des fronts et une feuille de prérequis dans les fichiers de démonstration. Les autres vues de la maquette (terrassement détaillé, OA/OANC, béton, TRC, planning, suivi 10 km et classeur final à 12 onglets) nécessitent de définir les colonnes et règles exactes à partir des rapports sources réels. Elles seront ajoutées dans les prochaines itérations.
