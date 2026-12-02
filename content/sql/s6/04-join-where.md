---
title: "JOIN con filtri e calcoli"
type: code
xp: 25
---

# Spiegazione
Dopo il `JOIN` puoi usare tutto quello che conosci: `WHERE`, calcoli, `ORDER BY`. Le colonne di entrambe le tabelle sono disponibili:

```sql
SELECT p.nome, o.quantita * p.prezzo AS spesa
FROM ordini AS o
JOIN prodotti AS p ON p.id = o.prodotto_id
WHERE p.categoria = 'armi';
```

# Esempio
```sql
SELECT o.id FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE p.prezzo > 30;
```

# Esercizio
Mostra `giorno`, il nome del prodotto (`prodotto`) e la `spesa` (quantità × prezzo) degli ordini con spesa **superiore a 40**, dalla spesa più alta (a parità di spesa, dal giorno più vecchio).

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
-- le colonne sono: giorno, prodotto, spesa
SELECT group_concat(name, ', ') = 'giorno, prodotto, spesa' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT o.giorno, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE o.quantita * p.prezzo > 40 ORDER BY spesa DESC, o.giorno));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT o.giorno, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE o.quantita * p.prezzo > 40 ORDER BY spesa DESC, o.giorno)) AND NOT EXISTS (SELECT * FROM (SELECT o.giorno, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE o.quantita * p.prezzo > 40 ORDER BY spesa DESC, o.giorno) EXCEPT SELECT * FROM risultato);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(giorno) || '|' || quote(prodotto) || '|' || quote(spesa) AS k FROM risultato)) = (SELECT group_concat(k, ';') FROM (SELECT quote(giorno) || '|' || quote(prodotto) || '|' || quote(spesa) AS k FROM (SELECT o.giorno, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE o.quantita * p.prezzo > 40 ORDER BY spesa DESC, o.giorno)));
```

# Suggerimenti
1. La spesa è `o.quantita * p.prezzo`.
2. Filtra con `WHERE o.quantita * p.prezzo > 40` e ordina con `ORDER BY spesa DESC, o.giorno`.

# Soluzione
```sql
SELECT o.giorno, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE o.quantita * p.prezzo > 40 ORDER BY spesa DESC, o.giorno;
```
