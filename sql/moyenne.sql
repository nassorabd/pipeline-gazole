SELECT
    id_station,
    date_maj,
    prix_gazole,
    -- AVG calcule la moyenne ; le cadre dit sur quelles lignes la faire, pour chaque ligne
ROUND( 
    AVG(prix_gazole) OVER (
        PARTITION BY id_station                                    -- trou 1 : "pour chaque ..." quoi ?
        ORDER BY date_maj                                        -- trou 2 : dans quel ordre, pour que "précédent" ait un sens ?
        RANGE BETWEEN INTERVAL '6 days' PRECEDING         -- trou 3 : combien de jours AVANT la ligne courante ?
                  AND CURRENT ROW
    ),
    3                           
    ) AS moyenne_7j      -- jusqu'à la ligne courante incluse
FROM prix
WHERE id_station = 1000001
ORDER BY date_maj;