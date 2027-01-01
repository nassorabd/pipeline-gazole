-- CTE "releves" : la requête de l'étape 4, avec le prix précédent de chaque relevé
WITH releves AS (
    SELECT
        id_station,
        date_maj,
        prix_gazole,
        LAG(prix_gazole) OVER (
            PARTITION BY id_station
            ORDER BY date_maj
        ) AS prix_precedent
    FROM prix
    WHERE id_station = 1000001
)
-- La variation = combien le prix a bougé depuis le relevé précédent (positif = hausse, négatif = baisse)
SELECT
    id_station,
    date_maj,
    prix_gazole,
    prix_precedent,
    prix_gazole - prix_precedent AS variation   -- trous 1 et 2 : quelle colonne moins quelle colonne ?
FROM releves
ORDER BY date_maj;