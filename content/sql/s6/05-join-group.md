---
title: "JOIN e GROUP BY"
type: code
xp: 25
---

# Spiegazione
Unendo `JOIN` e `GROUP BY` ottieni riassunti per cliente, per categoria…

```sql
SELECT c.nome, COUNT(*) AS ordini
FROM ordini AS o
JOIN clienti AS c ON c.id = o.cliente_id
GROUP BY c.nome;
```

Puoi anche **concatenare più JOIN**: `FROM ordini AS o JOIN clienti AS c ON … JOIN prodotti AS p ON …` unisce tre tabelle.

# Esempio
```sql
SELECT p.categoria, SUM(o.quantita) AS pezzi FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY p.categoria;
```

# Esercizio
Per ogni cliente che ha ordinato, mostra il nome (`cliente`) e quanto ha **speso in totale** (`totale`, somma di quantità × prezzo).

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
-- le colonne sono: cliente, totale
SELECT group_concat(name, ', ') = 'cliente, totale' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT c.nome AS cliente, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY c.nome));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT c.nome AS cliente, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY c.nome)) AND NOT EXISTS (SELECT * FROM (SELECT c.nome AS cliente, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY c.nome) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Servono due `JOIN`: uno per il cliente e uno per il prezzo del prodotto.
2. `SUM(o.quantita * p.prezzo) AS totale … GROUP BY c.nome`

# Soluzione
```sql
SELECT c.nome AS cliente, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY c.nome;
```
