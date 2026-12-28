import glob

# On va chercher la fonction charger() dans load.py
from load import charger

# sorted() range les fichiers du plus ancien au plus récent (les dates AAAA-MM-JJ se trient dans l'ordre)
for fichier in sorted(glob.glob("data/raw/prix_carburants_*.csv")):
    # On affiche le fichier en cours pour suivre l'avancement
    print("Chargement de :", fichier)
    # On charge ce fichier précis dans la base
    charger(fichier)