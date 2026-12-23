import logging
import os
from datetime import date

import requests

URL = "https://www.data.gouv.fr/api/1/datasets/r/edd67f5b-46d0-4663-9de9-e5db1c880160"
DOSSIER = "data/raw"

os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/extract.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def telecharger():
    reponse = requests.get(URL, timeout=30)
    reponse.raise_for_status()
    os.makedirs(DOSSIER, exist_ok=True)
    nom_fichier = DOSSIER + "/prix_carburants_" + str(date.today()) + ".csv"
    with open(nom_fichier, "wb") as fichier:
        fichier.write(reponse.content)
    logging.info("Fichier enregistré : " + nom_fichier + " (" + str(len(reponse.content)) + " octets)")


try:
    telecharger()
except requests.RequestException as erreur:
    logging.error("Échec du téléchargement : " + str(erreur))
    raise SystemExit(1)