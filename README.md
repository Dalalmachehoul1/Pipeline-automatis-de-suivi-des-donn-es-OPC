# Pipeline de Données Automatisé & Système de Suivi OPC

Solution de traitement automatisé et de pilotage des données d'avancement des travaux, développée avec Python, PostgreSQL, Docker et Power BI.

Ce projet portfolio s'inspire des besoins de suivi du projet LGV Kénitra–Marrakech. Il vise à centraliser, contrôler, transformer et analyser les données issues des rapports Excel des différents TOARC.

> **Note :** Les fichiers Excel utilisés dans cette démonstration contiennent des données synthétiques. Ils ne représentent pas l'avancement réel du chantier LGV Kénitra–Marrakech.

## 1. Présentation du projet

Le projet consiste à mettre en place un pipeline ETL automatisé permettant de traiter les rapports Excel de huit TOARC et de transformer les données en informations structurées et exploitables.

La solution comprend :
- L'extraction des données depuis les fichiers Excel.
- Le contrôle de la qualité et la détection des anomalies.
- La transformation et le calcul des indicateurs de performance.
- Le chargement des données validées dans PostgreSQL.
- La génération de rapports Excel.
- La détection automatique des nouveaux fichiers.
- La visualisation des indicateurs avec Power BI.

## 2. Architecture technique

```text
Rapports Excel (8 TOARC)
          |
          v
   Python / Pandas
          |
   Extraction des données
          |
          v
   Validation et contrôle
          |
          v
    Transformation
   Calcul des KPI
          |
          v
      PostgreSQL
          |
       +--+--+
       |     |
       v     v
    Excel  Power BI
    Rapports Tableau de bord

       Watchdog
          |
   Détection des nouveaux
       fichiers Excel
          |
   Déclenchement automatique
       du pipeline ETL
```

## 3. Technologies utilisées

| Domaine | Technologies |
|---|---|
| Programmation | Python |
| Traitement des données | Pandas, OpenPyXL |
| Base de données | PostgreSQL |
| Connexion à la base | SQLAlchemy, Psycopg |
| Conteneurisation | Docker, Docker Compose |
| Visualisation | Power BI, DAX |
| Automatisation | Watchdog |
| Tests | Pytest |
| Versionnement | Git, GitHub |

## 4. Fonctionnalités développées

### 4.1 Extraction des données
- Lecture des rapports Excel des huit TOARC.
- Extraction des données depuis la feuille `Suivi_Fronts`.
- Identification du fichier source pour assurer la traçabilité.

### 4.2 Validation et qualité des données
- Vérification des colonnes obligatoires.
- Contrôle des valeurs numériques et des quantités négatives.
- Détection des doublons.
- Identification des incohérences, notamment lorsque le volume réalisé dépasse le volume total.
- Séparation des données invalides et des anomalies détectées.

### 4.3 Transformation des données
- Harmonisation des noms de colonnes.
- Calcul des taux d'avancement.
- Calcul des écarts entre le réalisé et le prévisionnel.
- Attribution de statuts de suivi.

### 4.4 Chargement dans PostgreSQL
- Stockage des données validées.
- Connexion à PostgreSQL avec SQLAlchemy et Psycopg.
- Gestion du rechargement des enregistrements selon leurs clés métier.

### 4.5 Automatisation du pipeline
- Surveillance des dossiers de réception avec Watchdog.
- Détection des nouveaux fichiers Excel.
- Déclenchement automatique du pipeline après détection d'un fichier disponible.

### 4.6 Reporting et visualisation
- Génération de rapports Excel.
- Centralisation des indicateurs dans PostgreSQL.
- Création d'un tableau de bord Power BI pour suivre l'avancement des fronts et analyser les KPI.

## 5. Tableau de bord Power BI

Le tableau de bord Power BI permet de visualiser les indicateurs de suivi et d'analyser les données d'avancement chargées dans PostgreSQL.

### Aperçu du tableau de bord

![Tableau de bord Power BI – Suivi OPC](reports/dashboard/dashboard_preview.png)

**Fichier Power BI :** [Consulter le tableau de bord](reports/dashboard/OPC_Monitoring_Dashboard.pbix)

## 6. Structure du projet

```text
automated-opc-data-pipeline/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── archive/
│
├── database/
│   └── schema.sql
│
├── reports/
│   ├── dashboard/
│   │   ├── OPC_Monitoring_Dashboard.pbix
│   │   └── dashboard_preview.png
│   └── excel/
│
├── src/
│   ├── extraction/
│   ├── validation/
│   ├── transformation/
│   ├── loading/
│   ├── analytics/
│   ├── automation/
│   ├── config.py
│   ├── generate_data.py
│   └── pipeline.py
│
├── tests/
│   ├── test_transformation.py
│   └── test_validation.py
│
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
├── start_watcher.bat
└── README.md
```

## 7. Installation et exécution

### Prérequis
- Python 3.10 ou version supérieure.
- Docker Desktop.
- Git.
- Power BI Desktop pour consulter le tableau de bord.

### Étape 1 – Cloner le dépôt

```powershell
git clone https://github.com/Dalalmachehoul1/automated-opc-data-pipeline.git
cd automated-opc-data-pipeline
```

### Étape 2 – Créer l'environnement virtuel

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Étape 3 – Installer les dépendances

```powershell
pip install -r requirements.txt
```

### Étape 4 – Configurer les variables d'environnement

```powershell
Copy-Item .env.example .env
```

Configurer les paramètres de connexion PostgreSQL dans le fichier `.env`.

### Étape 5 – Démarrer PostgreSQL

```powershell
docker compose up -d
```

### Étape 6 – Générer les rapports Excel de démonstration

```powershell
python -m src.generate_data
```

### Étape 7 – Exécuter le pipeline ETL

```powershell
python -m src.pipeline
```

### Étape 8 – Lancer la surveillance automatique

```powershell
python -m src.automation.watcher
```

### Étape 9 – Exécuter les tests

```powershell
python -m pytest -v
```

## 8. Périmètre actuel et perspectives d'évolution

La version actuelle est un MVP centré sur le suivi des fronts et le traitement des rapports Excel de démonstration.

Les évolutions envisagées sont :
- Extension du traitement aux autres modules de suivi du chantier.
- Amélioration de l'orchestration et du chargement incrémental.
- Renforcement de la gestion des erreurs et de la journalisation.
- Enrichissement de l'analyse historique des KPI.
- Amélioration de l'interactivité du tableau de bord.

## 9. Auteur

**Dalal Machehoul**

Étudiante en Master Informatique – Gouvernance et Transformation Digitale.

Centres d'intérêt : Data Engineering, Business Intelligence, Data Analytics et Intelligence Artificielle.

- [GitHub](https://github.com/DalalMachehoul)
