---
title: "IN con una sottoquery"
type: code
xp: 25
---

# Spiegazione
Se la sottoquery restituisce **una colonna con tanti valori**, si usa con `IN`:

```sql
SELECT nome FROM clienti
WHERE id IN (SELECT cliente_id FROM ordini WHERE quantita > 1);
```

→ i clienti che hanno fatto almeno un ordine con più di un pezzo.

# Esempio
```sql
SELECT nome FROM prodotti WHERE id IN (SELECT prodotto_id FROM ordini);
```

# Esercizio
Mostra il `nome` dei clienti che hanno ordinato **almeno un prodotto della categoria armi** (usa `IN` con sottoquery).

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
-- le colonne sono: nome
SELECT group_concat(name, ', ') = 'nome' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome FROM clienti WHERE id IN (SELECT o.cliente_id FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE p.categoria = 'armi')));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome FROM clienti WHERE id IN (SELECT o.cliente_id FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE p.categoria = 'armi'))) AND NOT EXISTS (SELECT * FROM (SELECT nome FROM clienti WHERE id IN (SELECT o.cliente_id FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE p.categoria = 'armi')) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. La sottoquery deve restituire gli id dei clienti che hanno ordinato armi.
2. Dentro la sottoquery serve un `JOIN` tra ordini e prodotti.

# Soluzione
```sql
SELECT nome FROM clienti WHERE id IN (SELECT o.cliente_id FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE p.categoria = 'armi');
```
