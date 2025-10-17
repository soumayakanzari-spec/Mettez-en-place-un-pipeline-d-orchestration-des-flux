Projet d'Orchestration de Flux de Données - BottleNeck
📋 Contexte du Projet
Ce projet vise à automatiser le traitement des données de ventes pour BottleNeck, remplaçant un processus manuel chronophage par un pipeline orchestré via Kestra. L'objectif est d'industrialiser le nettoyage, la jointure, le calcul du chiffre d'affaires et la segmentation des vins.

🎯 Objectifs
Automatiser le traitement mensuel des données de ventes

Assurer la qualité des données via des tests intégrés

Produire des rapports fiables pour les équipes métiers

Segmenter automatiquement les vins (millésimes vs ordinaires)
📊 Structure des Fichiers
text
projet-orchestration-bottleneck/
├── 🐳 kestra/
│   ├── Kestra_final.yaml              # Workflow de production
│   └── Kestra_test.yaml               # Workflow de tests
├── 🐍 scripts/
│   ├── clean_erp.py                   # Nettoyage données ERP
│   ├── clean_web.py                   # Nettoyage données web
│   ├── clean_liaison.py               # Nettoyage données liaison
│   ├── fusion.py                      # Jointure des données
│   ├── generate_ca.py                 # Calcul du chiffre d'affaires
│   ├── zscore_segment.py              # Segmentation des vins
│   ├── extract_ordinary.py            # Extraction vins ordinaires
│   ├── extract_premium.py             # Extraction vins premium
│   ├── export_ca.py                   # Export rapport CA
│   ├── test_jointure.py               # Test de la jointure
│   ├── test_ca.py                     # Test du calcul CA
│   └── test_zscore_millesime.py       # Test segmentation
├── 📁 data/
│   ├── erp.csv                        # Données produits et prix
│   ├── web.csv                        # Données ventes en ligne
│   └── liaison.csv                    # Table de correspondance
├── 📁 output/                         # Résultats générés
└── 📄 requirements.txt               # Dépendances Python
🔧 Fonctionnalités
🔍 Nettoyage des Données
Dédoublonnage des enregistrements

Validation des formats et types

Agrégation des ventes par référence produit

Export en CSV et Parquet

🔗 Fusion des Sources
Jointure des données ERP, web et liaison

Vérification de l'intégrité des relations

Création d'un dataset unifié

💰 Calcul du Chiffre d'Affaires
Multiplication prix × quantités vendues

Agrégation par produit et global

Export automatique en Excel

🍷 Segmentation des Vins
Calcul du Z-score sur les prix

Classification automatique :

Millésimes (Z-score > 2)

Ordinaires (Z-score ≤ 2)

Export des segments séparés

🧪 Tests et Validation
✅ Tests Implémentés
Test de jointure : Vérification du nombre de lignes (714 attendues)

Test de dédoublonnage : Absence de doublons sur les clés

Test du CA : Validation du chiffre d'affaires total (70 568,60 €)

Test de segmentation : Vérification du nombre de vins millésimes (30)

🔍 Qualité des Données
Valeurs manquantes détectées et traitées

Cohérence des types de données

Intégrité des relations entre tables

⚙️ Configuration Kestra
Workflows Définis
Kestra_final.yaml : Pipeline de production avec déclenchement mensuel

Kestra_test.yaml : Pipeline de tests avec validation complète

Planification
yaml
triggers:
  - id: monthly_trigger
    type: io.kestra.core.models.triggers.types.Schedule
    cron: "0 9 15 * *"  # Tous les 15 du mois à 9h
🛠️ Stack Technique
Composant	Technologie	Usage
Orchestration	Kestra	Coordination des workflows
Traitement SQL	DuckDB	Requêtes et agrégations
Traitement données	Python + Pandas	Nettoyage et transformation
Conteneurisation	Docker	Isolation des environnements
Base de données	PostgreSQL (optionnel)	Stockage des résultats
Export	CSV, Parquet, Excel	Formats de sortie
🚀 Installation et Exécution
Prérequis
Docker et Docker Compose

Kestra (via Docker)

Python 3.11+

Démarrage
bash
# Cloner le projet
git clone <repository-url>
cd projet-orchestration-bottleneck

# Démarrer Kestra
docker-compose up -d

# Accéder à l'interface Kestra
# http://localhost:8080
Exécution Manuelle
bash
# Nettoyage des données
python scripts/clean_erp.py
python scripts/clean_web.py
python scripts/clean_liaison.py

# Fusion et calculs
python scripts/fusion.py
python scripts/generate_ca.py
python scripts/zscore_segment.py

# Tests
python scripts/test_jointure.py
python scripts/test_ca.py
python scripts/test_zscore_millesime.py
📈 Résultats et Métriques
Chiffres Clés
Réduction données : 1513 → 1428 lignes (ERP)

Ventes agrégées : 1428 → 714 lignes (Web)

CA total : 70 568,60 €

Vins millésimes : 30 produits identifiés

Avantages Business
⏱️ Gain de temps : Traitement automatique vs manuel

✅ Fiabilité : Tests automatisés garantissant la qualité

📊 Reporting : Rapports prêts à l'emploi pour les équipes

🔄 Reproductibilité : Processus standardisé et versionné

🔮 Évolutions Futures
Intégration Cloud : Connexion à des data lakes (S3, GCS)

Notifications : Alertes email/Slack sur les anomalies

Dashboards : Visualisation temps réel des KPIs

ML Integration : Prédiction des tendances de vente

API REST : Exposition des résultats via endpoints