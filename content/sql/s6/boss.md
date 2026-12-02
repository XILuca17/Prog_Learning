---
title: "Boss: il mercante dei tre registri"
type: boss
xp: 120
---

# Spiegazione
Il mercante tiene clienti, prodotti e ordini in tre registri separati. Crea tre viste (`CREATE VIEW nome AS SELECT …;`).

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
Vista `scontrini`: per ogni ordine `cliente` (nome), `prodotto` (nome) e `spesa` (quantità × prezzo), ordinati per id dell'ordine.

# Test 1
```sql
-- le colonne sono: cliente, prodotto, spesa
SELECT group_concat(name, ', ') = 'cliente, prodotto, spesa' FROM (SELECT name FROM pragma_table_info('scontrini') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM scontrini) = (SELECT COUNT(*) FROM (SELECT c.nome AS cliente, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id ORDER BY o.id));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM scontrini EXCEPT SELECT * FROM (SELECT c.nome AS cliente, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id ORDER BY o.id)) AND NOT EXISTS (SELECT * FROM (SELECT c.nome AS cliente, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id ORDER BY o.id) EXCEPT SELECT * FROM scontrini);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(cliente) || '|' || quote(prodotto) || '|' || quote(spesa) AS k FROM scontrini)) = (SELECT group_concat(k, ';') FROM (SELECT quote(cliente) || '|' || quote(prodotto) || '|' || quote(spesa) AS k FROM (SELECT c.nome AS cliente, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id ORDER BY o.id)));
```

# Suggerimenti 1
1. Due `JOIN` su `ordini`.
2. `ORDER BY o.id`

# Fase 2
Vista `incasso_categorie`: per ogni `categoria` di prodotto **ordinata almeno una volta**, l'`incasso` totale, dalla più redditizia.

# Test 2
```sql
-- le colonne sono: categoria, incasso
SELECT group_concat(name, ', ') = 'categoria, incasso' FROM (SELECT name FROM pragma_table_info('incasso_categorie') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM incasso_categorie) = (SELECT COUNT(*) FROM (SELECT p.categoria, SUM(o.quantita * p.prezzo) AS incasso FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY p.categoria ORDER BY incasso DESC));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM incasso_categorie EXCEPT SELECT * FROM (SELECT p.categoria, SUM(o.quantita * p.prezzo) AS incasso FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY p.categoria ORDER BY incasso DESC)) AND NOT EXISTS (SELECT * FROM (SELECT p.categoria, SUM(o.quantita * p.prezzo) AS incasso FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY p.categoria ORDER BY incasso DESC) EXCEPT SELECT * FROM incasso_categorie);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(categoria) || '|' || quote(incasso) AS k FROM incasso_categorie)) = (SELECT group_concat(k, ';') FROM (SELECT quote(categoria) || '|' || quote(incasso) AS k FROM (SELECT p.categoria, SUM(o.quantita * p.prezzo) AS incasso FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY p.categoria ORDER BY incasso DESC)));
```

# Suggerimenti 2
1. `JOIN` tra ordini e prodotti, `GROUP BY p.categoria`.
2. `ORDER BY incasso DESC`

# Fase 3
Vista `clienti_attivi`: **tutti** i clienti con `nome`, numero di ordini (`ordini`) e pezzi totali (`pezzi`, 0 per chi non ha ordinato), in ordine di nome.

# Test 3
```sql
-- le colonne sono: nome, ordini, pezzi
SELECT group_concat(name, ', ') = 'nome, ordini, pezzi' FROM (SELECT name FROM pragma_table_info('clienti_attivi') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM clienti_attivi) = (SELECT COUNT(*) FROM (SELECT c.nome, COUNT(o.id) AS ordini, COALESCE(SUM(o.quantita), 0) AS pezzi FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome ORDER BY c.nome));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM clienti_attivi EXCEPT SELECT * FROM (SELECT c.nome, COUNT(o.id) AS ordini, COALESCE(SUM(o.quantita), 0) AS pezzi FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome ORDER BY c.nome)) AND NOT EXISTS (SELECT * FROM (SELECT c.nome, COUNT(o.id) AS ordini, COALESCE(SUM(o.quantita), 0) AS pezzi FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome ORDER BY c.nome) EXCEPT SELECT * FROM clienti_attivi);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(ordini) || '|' || quote(pezzi) AS k FROM clienti_attivi)) = (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(ordini) || '|' || quote(pezzi) AS k FROM (SELECT c.nome, COUNT(o.id) AS ordini, COALESCE(SUM(o.quantita), 0) AS pezzi FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome ORDER BY c.nome)));
```

# Suggerimenti 3
1. `LEFT JOIN` per tenere anche Dea; `COUNT(o.id)` per non contare i NULL.
2. `SUM` di niente è NULL: `COALESCE(SUM(o.quantita), 0)`.

# Suggerimenti
1. Due `JOIN` su `ordini`.
2. `ORDER BY o.id`

# Soluzione
```sql
CREATE VIEW scontrini AS
SELECT c.nome AS cliente, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id ORDER BY o.id;

CREATE VIEW incasso_categorie AS
SELECT p.categoria, SUM(o.quantita * p.prezzo) AS incasso FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY p.categoria ORDER BY incasso DESC;

CREATE VIEW clienti_attivi AS
SELECT c.nome, COUNT(o.id) AS ordini, COALESCE(SUM(o.quantita), 0) AS pezzi FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome ORDER BY c.nome;
```
