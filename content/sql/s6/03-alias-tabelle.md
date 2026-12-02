---
title: "Nomi brevi per le tabelle"
type: code
xp: 25
---

# Spiegazione
Scrivere `ordini.cliente_id` ogni volta è lungo: si dà un **alias** alla tabella.

```sql
SELECT o.id, p.nome, o.quantita
FROM ordini AS o
JOIN prodotti AS p ON p.id = o.prodotto_id;
```

`o` sta per `ordini`, `p` per `prodotti`.

# Esempio
```sql
SELECT c.nome, o.giorno FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id;
```

# Esercizio
Usando gli alias, mostra per ogni ordine il nome del prodotto (`prodotto`) e la `quantita`.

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
-- le colonne sono: prodotto, quantita
SELECT group_concat(name, ', ') = 'prodotto, quantita' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT p.nome AS prodotto, o.quantita FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT p.nome AS prodotto, o.quantita FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id)) AND NOT EXISTS (SELECT * FROM (SELECT p.nome AS prodotto, o.quantita FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. `FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id`
2. Seleziona `p.nome AS prodotto, o.quantita`.

# Soluzione
```sql
SELECT p.nome AS prodotto, o.quantita FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id;
```
