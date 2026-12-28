import psycopg

# On va chercher la fonction transformer() dans transform.py
from transform import transformer


# fichier=None : si aucun fichier n'est donné, transformer() prendra le plus récent
def charger(fichier=None):
    # On nettoie le fichier avec la fonction de transform.py
    df = transformer(fichier)

    # Table stations : ce qui décrit chaque station
    stations = df[["id", "code_postal", "adresse", "ville", "departement"]]

    # Table prix : ce qui se mesure dans le temps ; la colonne id est renommée id_station comme dans la base
    prix = df[["id", "date_maj", "prix_gazole"]]
    prix = prix.rename(columns={"id": "id_station"})

    print(stations.shape)
    print(prix.shape)

    with psycopg.connect("dbname=gazole") as connexion:
        with connexion.cursor() as curseur:
            # On transforme le tableau en liste de tuples : une ligne = un tuple (id, code_postal, adresse, ville, departement)
            lignes = list(stations.itertuples(index=False, name=None))

            # executemany envoie la même requête pour chaque ligne ; chaque %s est remplacé par une valeur, dans l'ordre
            # ON CONFLICT (id) DO NOTHING : si l'id existe déjà dans la table, la base ignore la ligne au lieu de planter ou de créer un doublon
            curseur.executemany(
                "INSERT INTO stations (id, code_postal, adresse, ville, departement) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (id) DO NOTHING",
                lignes,
            )

            # Même principe pour les prix : le tableau devient une liste de tuples
            lignes_prix = list(prix.itertuples(index=False, name=None))

            # La clé primaire de prix est le couple (id_station, date_maj) : c'est lui qui sert à reconnaître un doublon
            curseur.executemany(
                "INSERT INTO prix (id_station, date_maj, prix_gazole) VALUES (%s, %s, %s) ON CONFLICT (id_station, date_maj) DO NOTHING",
                lignes_prix,
            )

            # On compte ce qui est maintenant dans les deux tables
            curseur.execute("SELECT COUNT(*) FROM prix")
            print("Prix en base :", curseur.fetchone()[0])
            curseur.execute("SELECT COUNT(*) FROM stations")
            print("Stations en base :", curseur.fetchone()[0])
    # En sortant du bloc with sans erreur, psycopg valide (commit) automatiquement les insertions


# Ce bloc ne s'exécute que si on lance ce fichier directement (python src/load.py), pas quand un autre script l'importe
if __name__ == "__main__":
    charger()