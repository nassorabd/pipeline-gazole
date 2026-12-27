CREATE TABLE IF NOT EXISTS stations
(id BIGINT PRIMARY KEY, code_postal TEXT, adresse TEXT,
ville TEXT, departement TEXT);


CREATE TABLE IF NOT EXISTS prix
(id_station BIGINT REFERENCES stations(id), date_maj TIMESTAMPTZ, prix_gazole NUMERIC(5,3),
PRIMARY KEY (id_station, date_maj));