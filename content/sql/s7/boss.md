---
title: "Boss: l'oracolo delle domande annidate"
type: boss
xp: 120
---

# Spiegazione
L'oracolo risponde solo a domande dentro altre domande. Crea tre viste (`CREATE VIEW nome AS …;`).

# Esempio
```sql
CREATE VIEW esempio AS
SELECT nome FROM eroi;
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Leggi l'obiettivo della fase attuale nella lista qui sotto.

# Dati
```sql
CREATE TABLE clienti (id INTEGER PRIMARY KEY, nome TEXT, citta TEXT);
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
  (6, 1, 4, 1, '2026-01-12');
```

# Codice
```sql
-- crea qui le tue viste
```

# Fase 1
Vista `sopra_media`: `nome` e `prezzo` dei prodotti più cari della **media** dei prezzi.

# Test 1
```sql
-- le colonne sono: nome, prezzo
SELECT group_concat(name, ', ') = 'nome, prezzo' FROM (SELECT name FROM pragma_table_info('sopra_media') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM sopra_media) = (SELECT COUNT(*) FROM (SELECT nome, prezzo FROM prodotti WHERE prezzo > (SELECT AVG(prezzo) FROM prodotti)));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM sopra_media EXCEPT SELECT * FROM (SELECT nome, prezzo FROM prodotti WHERE prezzo > (SELECT AVG(prezzo) FROM prodotti))) AND NOT EXISTS (SELECT * FROM (SELECT nome, prezzo FROM prodotti WHERE prezzo > (SELECT AVG(prezzo) FROM prodotti)) EXCEPT SELECT * FROM sopra_media);
```

# Suggerimenti 1
1. Una sottoquery con `AVG(prezzo)`.
2. `WHERE prezzo > (SELECT AVG(prezzo) FROM prodotti)`

# Fase 2
Vista `mai_venduti`: `nome` e `categoria` dei prodotti che **nessuno** ha ordinato, usando `NOT EXISTS`.

# Test 2
```sql
-- le colonne sono: nome, categoria
SELECT group_concat(name, ', ') = 'nome, categoria' FROM (SELECT name FROM pragma_table_info('mai_venduti') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM mai_venduti) = (SELECT COUNT(*) FROM (SELECT p.nome, p.categoria FROM prodotti AS p WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id)));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM mai_venduti EXCEPT SELECT * FROM (SELECT p.nome, p.categoria FROM prodotti AS p WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id))) AND NOT EXISTS (SELECT * FROM (SELECT p.nome, p.categoria FROM prodotti AS p WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id)) EXCEPT SELECT * FROM mai_venduti);
```

# Suggerimenti 2
1. Collega la sottoquery con `o.prodotto_id = p.id`.
2. `WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id)`

# Fase 3
Vista `miglior_cliente`: usando `WITH`, calcola il totale speso da ogni cliente e mostra `nome` e `totale` del cliente che ha speso **di più**.

# Test 3
```sql
-- le colonne sono: nome, totale
SELECT group_concat(name, ', ') = 'nome, totale' FROM (SELECT name FROM pragma_table_info('miglior_cliente') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM miglior_cliente) = (SELECT COUNT(*) FROM (WITH tot AS (SELECT o.cliente_id, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY o.cliente_id) SELECT c.nome, t.totale FROM tot AS t JOIN clienti AS c ON c.id = t.cliente_id WHERE t.totale = (SELECT MAX(totale) FROM tot)));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM miglior_cliente EXCEPT SELECT * FROM (WITH tot AS (SELECT o.cliente_id, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY o.cliente_id) SELECT c.nome, t.totale FROM tot AS t JOIN clienti AS c ON c.id = t.cliente_id WHERE t.totale = (SELECT MAX(totale) FROM tot))) AND NOT EXISTS (SELECT * FROM (WITH tot AS (SELECT o.cliente_id, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY o.cliente_id) SELECT c.nome, t.totale FROM tot AS t JOIN clienti AS c ON c.id = t.cliente_id WHERE t.totale = (SELECT MAX(totale) FROM tot)) EXCEPT SELECT * FROM miglior_cliente);
```

# Suggerimenti 3
1. La CTE `tot` ha `cliente_id` e `totale`.
2. Poi `JOIN clienti` e tieni la riga con `totale = (SELECT MAX(totale) FROM tot)` (oppure `ORDER BY totale DESC LIMIT 1`).

# Suggerimenti
1. Una sottoquery con `AVG(prezzo)`.
2. `WHERE prezzo > (SELECT AVG(prezzo) FROM prodotti)`

# Soluzione
```sql
CREATE VIEW sopra_media AS
SELECT nome, prezzo FROM prodotti WHERE prezzo > (SELECT AVG(prezzo) FROM prodotti);

CREATE VIEW mai_venduti AS
SELECT p.nome, p.categoria FROM prodotti AS p WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id);

CREATE VIEW miglior_cliente AS
WITH tot AS (SELECT o.cliente_id, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY o.cliente_id) SELECT c.nome, t.totale FROM tot AS t JOIN clienti AS c ON c.id = t.cliente_id WHERE t.totale = (SELECT MAX(totale) FROM tot);
```
