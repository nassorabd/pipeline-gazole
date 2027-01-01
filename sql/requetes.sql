
-- CTE 1 : on numérote les prix de chaque station, du plus récent au plus ancien (étape 1)
WITH classement AS (
    SELECT
        id_station,
        date_maj,
        prix_gazole,
        ROW_NUMBER() OVER (
            PARTITION BY id_station
            ORDER BY date_maj DESC
        ) AS rang
    FROM prix
),
-- CTE 2 : on garde le dernier prix de chaque station et on y colle son département (étape 2)
derniers AS (
    SELECT c.id_station, s.departement, s.ville, c.prix_gazole
    FROM classement c
    JOIN stations s ON s.id = c.id_station
    WHERE c.rang = 1
),
-- CTE 3 : on numérote maintenant les stations de chaque département, de la moins chère à la plus chère
moins_chers AS (
    SELECT
        id_station,
        departement,
        ville,
        prix_gazole,
        ROW_NUMBER() OVER (
            PARTITION BY departement           -- trou 1 : "pour chaque ..." quoi ?
            ORDER BY prix_gazole ASC           -- trou 2 : la colonne qu'on veut classer, du plus petit au plus grand
        ) AS rang_dept
    FROM derniers
)
-- On garde la n°1 de chaque département ; ORDER BY departement les affiche dans l'ordre alphabétique
SELECT departement, ville, prix_gazole
FROM moins_chers
WHERE rang_dept = 1                  -- trou 3 : quel rang garde-t-on ?
ORDER BY departement
LIMIT 10;                              -- 10 lignes seulement pour vérifier vite