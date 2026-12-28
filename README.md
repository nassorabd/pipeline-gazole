# Pipeline Gazole

Pipeline de données qui récupère les prix du Gazole en France, les nettoie et les charge dans une base PostgreSQL.

Source : data.gouv.fr, "Prix des carburants, flux instantané v2" (données ouvertes).

## Lancer le projet

Prérequis : Ubuntu (WSL), Python, PostgreSQL, un environnement virtuel avec les outils de requirements.txt.

1. Créer les tables (une seule fois) : psql gazole -f sql/schema.sql
2. Télécharger le fichier du jour : python src/extract.py
3. Nettoyer et charger dans la base : python src/load.py

Le fichier brut est enregistré dans data/raw avec la date du jour, et le journal d'exécution dans logs/extract.log.

## Décisions de nettoyage

- Lignes sans prix du Gazole : supprimées avant le chargement, car une ligne sans prix ne peut pas avoir de date de mise à jour, et la clé primaire de la table prix ne peut pas contenir de case vide.
- Stations conservées : seulement celles qui ont un prix du Gazole. Une station sans prix apparaîtra dans la base le jour où elle en affichera un.
- Code postal : lu comme du texte, car un nombre supprime le zéro du début (06110 deviendrait 6110).

## Schéma de la base

- stations : id (clé primaire), code_postal, adresse, ville, departement. Elle décrit chaque station.
- prix : id_station (clé étrangère vers stations), date_maj, prix_gazole. La clé primaire est le couple (id_station, date_maj).

Le chargement est idempotent : relancer load.py sur le même fichier ne crée aucun doublon (ON CONFLICT DO NOTHING).

## Limites actuelles

- L'extraction est lancée à la main, la planification automatique viendra plus tard.
- Seul le Gazole est conservé.