# Dati condivisi dai livelli SQL (tabelle piccole, facili da leggere a occhio).
EROI = """CREATE TABLE eroi (id INTEGER PRIMARY KEY, nome TEXT, classe TEXT, livello INTEGER, oro INTEGER, citta TEXT);
INSERT INTO eroi VALUES
  (1, 'Ada', 'maga', 12, 340, 'Roma'),
  (2, 'Brando', 'guerriero', 8, 120, 'Milano'),
  (3, 'Cleo', 'ladra', 15, 990, 'Roma'),
  (4, 'Dario', 'guerriero', 3, 15, 'Napoli'),
  (5, 'Elsa', 'maga', 7, 210, NULL),
  (6, 'Fabio', 'chierico', 10, 75, 'Milano'),
  (7, 'Gaia', 'ladra', 5, 450, 'Torino'),
  (8, 'Ivo', 'guerriero', 12, 300, NULL);"""

GIOCHI = """CREATE TABLE giochi (id INTEGER PRIMARY KEY, titolo TEXT, genere TEXT, anno INTEGER, prezzo REAL, voto INTEGER);
INSERT INTO giochi VALUES
  (1, 'Pixel Quest', 'avventura', 2019, 19.99, 8),
  (2, 'Byte Racer', 'corse', 2021, 29.99, 7),
  (3, 'Code Dungeon', 'avventura', 2023, 24.99, NULL),
  (4, 'Slime Party', 'party', 2020, 9.99, 6),
  (5, 'Dragon Bits', 'gdr', 2022, 39.99, 9),
  (6, 'Pixel Quest 2', 'avventura', 2024, 29.99, 9),
  (7, 'Retro Kart', 'corse', 2018, 14.99, NULL),
  (8, 'Bit Farm', 'simulazione', 2021, 19.99, 7);"""

NEGOZIO = """CREATE TABLE clienti (id INTEGER PRIMARY KEY, nome TEXT, citta TEXT);
INSERT INTO clienti VALUES (1, 'Ada', 'Roma'), (2, 'Bob', 'Milano'), (3, 'Cid', 'Roma'), (4, 'Dea', 'Torino');
CREATE TABLE prodotti (id INTEGER PRIMARY KEY, nome TEXT, categoria TEXT, prezzo INTEGER);
INSERT INTO prodotti VALUES (1, 'spada', 'armi', 50), (2, 'scudo', 'armi', 35), (3, 'pozione', 'consumabili', 5), (4, 'mappa', 'oggetti', 12), (5, 'arco', 'armi', 40);
CREATE TABLE ordini (id INTEGER PRIMARY KEY, cliente_id INTEGER REFERENCES clienti(id), prodotto_id INTEGER REFERENCES prodotti(id), quantita INTEGER, giorno TEXT);
INSERT INTO ordini VALUES
  (1, 1, 1, 1, '2026-01-03'),
  (2, 1, 3, 4, '2026-01-03'),
  (3, 2, 2, 1, '2026-01-05'),
  (4, 3, 3, 10, '2026-01-07'),
  (5, 2, 5, 2, '2026-01-09'),
  (6, 1, 4, 1, '2026-01-12');"""

DIPENDENTI = """CREATE TABLE dipendenti (id INTEGER PRIMARY KEY, nome TEXT, ruolo TEXT, capo_id INTEGER, reparto TEXT, stipendio INTEGER);
INSERT INTO dipendenti VALUES
  (1, 'Regina', 'direttrice', NULL, 'direzione', 5000),
  (2, 'Marco', 'responsabile', 1, 'forgia', 3200),
  (3, 'Nina', 'responsabile', 1, 'magia', 3400),
  (4, 'Olaf', 'fabbro', 2, 'forgia', 2100),
  (5, 'Pia', 'fabbra', 2, 'forgia', 2300),
  (6, 'Quin', 'mago', 3, 'magia', 2600),
  (7, 'Rita', 'maga', 3, 'magia', 2600),
  (8, 'Sam', 'apprendista', 6, 'magia', 1500);"""
