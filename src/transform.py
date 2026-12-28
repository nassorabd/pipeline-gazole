import glob 

import pandas as pd 

# fichier=None : le paramètre est facultatif, s'il n'est pas donné il vaut None (rien)
def transformer(fichier=None):
    # Si aucun fichier n'est donné, on prend le plus récent, comme avant
    if fichier is None:
        fichier = max(glob.glob("data/raw/prix_carburants_*.csv"))


    # dtype={"Code postal": str} force cette colonne à rester du texte, donc le zéro du début est conservé
    df = pd.read_csv(fichier, sep=";", dtype={"Code postal": str})


    colonnes = ["id","Code postal", "Adresse", "Ville", "Prix Gazole mis à jour le", "Prix Gazole", "Département"]
    df = df[colonnes]
    df = df.dropna(subset=["Prix Gazole"])
    
    df = df.rename(columns={"Code postal": "code_postal", "Adresse": "adresse", "Prix Gazole": "prix_gazole",
    "Ville": "ville", "Prix Gazole mis à jour le": "date_maj", "Département": "departement"})
    
    # to_datetime transforme le texte "2026-12-26T07:45:06+00:00" en vraie date avec heure et fuseau horaire (UTC)
    df["date_maj"] = pd.to_datetime(df["date_maj"])

    return df
    

# Ce bloc ne s'exécute que si on lance ce fichier directement (python src/transform.py), pas quand load.py l'importe
if __name__ == "__main__":
    df = transformer()
    print("Lignes, colonnes :", df.shape)
    print(df.dtypes)

