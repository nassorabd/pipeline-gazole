import glob
import os


def test_fichier_du_jour_non_vide():
    # glob liste tous les fichiers qui correspondent au motif (l'étoile remplace la date)
    fichiers = glob.glob("data/raw/prix_carburants_*.csv")

    # assert veut dire "vérifier que" : si c'est faux, le test échoue.
    # Ici on vérifie qu'au moins un fichier a été téléchargé
    assert len(fichiers) > 0

    # Les dates sont écrites AAAA-MM-JJ, donc le nom le plus grand est le fichier le plus récent
    dernier = max(fichiers)

    # On vérifie que ce fichier n'est pas vide (taille en octets supérieure à 0)
    assert os.path.getsize(dernier) > 0