import psycopg

# On va chercher la fonction transformer() dans transform.py
from transform import transformer

df= transformer()
stations = df[["id","code_postal", "adresse", "ville", "departement"]]

prix = df [["id", "date_maj", "prix_gazole"]]
prix = prix.rename(columns={"id" : "id_station"})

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
        # Même principe que pour les stations : le tableau devient une liste de tuples
        lignes_prix = list(prix.itertuples(index=False, name=None))

        # La clé primaire de prix est le couple (id_station, date_maj) : c'est lui qui sert à reconnaître un doublon
        curseur.executemany(
            "INSERT INTO prix (id_station, date_maj, prix_gazole) VALUES (%s, %s, %s) ON CONFLICT (id_station, date_maj) DO NOTHING",
            lignes_prix,
        )

        # On compte les lignes de prix, comme on l'a fait pour les stations
        curseur.execute("SELECT COUNT(*) FROM prix")
        print("Prix en base :", curseur.fetchone()[0])
        # On compte ce qui est maintenant dans la table
        curseur.execute("SELECT COUNT(*) FROM stations")
        print("Stations en base :", curseur.fetchone()[0])
# En sortant du bloc with sans erreur, psycopg valide (commit) automatiquement les insertions


