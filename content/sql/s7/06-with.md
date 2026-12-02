---
title: "Dare un nome a una sottoquery: WITH"
type: code
xp: 25
---

# Spiegazione
Quando una sottoquery diventa lunga, `WITH` le dà un **nome** e la scrive **prima** della query principale (si chiama CTE):

```sql
WITH spese AS (
  SELECT cliente_id, SUM(quantita) AS pezzi FROM ordini GROUP BY cliente_id
)
SELECT * FROM spese WHERE pezzi > 2;
```

È più leggibile di una sottoquery annidata.

# Esempio
```sql
WITH romani AS (SELECT * FROM clienti WHERE citta = 'Roma') SELECT nome FROM romani;
```

# Esercizio
Con `WITH` calcola per ogni ordine la spesa (quantità × prezzo) in una CTE chiamata `spese` (colonne `cliente_id`, `spesa`); poi mostra `cliente_id` e la spesa **massima** di ciascun cliente (colonna `massima`).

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
-- scrivi qui la tua query

```

# Test
```sql
-- le colonne sono: cliente_id, massima
SELECT group_concat(name, ', ') = 'cliente_id, massima' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (WITH spese AS (SELECT o.cliente_id, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id) SELECT cliente_id, MAX(spesa) AS massima FROM spese GROUP BY cliente_id));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (WITH spese AS (SELECT o.cliente_id, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id) SELECT cliente_id, MAX(spesa) AS massima FROM spese GROUP BY cliente_id)) AND NOT EXISTS (SELECT * FROM (WITH spese AS (SELECT o.cliente_id, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id) SELECT cliente_id, MAX(spesa) AS massima FROM spese GROUP BY cliente_id) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Dentro la CTE: `JOIN` tra ordini e prodotti.
2. Fuori: `SELECT cliente_id, MAX(spesa) AS massima FROM spese GROUP BY cliente_id`

# Soluzione
```sql
WITH spese AS (SELECT o.cliente_id, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id) SELECT cliente_id, MAX(spesa) AS massima FROM spese GROUP BY cliente_id;
```
