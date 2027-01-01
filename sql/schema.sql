CREATE TABLE IF NOT EXISTS stations
(id BIGINT PRIMARY KEY, code_postal TEXT, adresse TEXT,
ville TEXT, departement TEXT);


CREATE TABLE IF NOT EXISTS prix
(id_station BIGINT REFERENCES stations(id), date_maj TIMESTAMPTZ, prix_gazole NUMERIC(5,3),
PRIMARY KEY (id_station, date_maj));


-- L'index sur date_maj accélère les recherches par date : la clé primaire ne sert que quand on cherche par id_station d'abord
CREATE INDEX IF NOT EXISTS idx_prix_date_maj ON prix (date_maj);