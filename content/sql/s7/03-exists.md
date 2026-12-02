---
title: "Esiste? EXISTS e NOT EXISTS"
type: code
xp: 25
---

# Spiegazione
`EXISTS (sottoquery)` è vero se la sottoquery restituisce **almeno una riga**. La sottoquery può usare la riga esterna:

```sql
SELECT c.nome FROM clienti AS c
WHERE EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id);
```

`NOT EXISTS` è il contrario: nessuna riga.

# Esempio
```sql
SELECT p.nome FROM prodotti AS p WHERE EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id AND o.quantita > 1);
```

# Esercizio
Mostra il `nome` dei clienti che **non** hanno mai ordinato, usando `NOT EXISTS`.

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
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT c.nome FROM clienti AS c WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id)));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT c.nome FROM clienti AS c WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id))) AND NOT EXISTS (SELECT * FROM (SELECT c.nome FROM clienti AS c WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id)) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Collega la sottoquery al cliente esterno: `o.cliente_id = c.id`.
2. `WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id)`

# Soluzione
```sql
SELECT c.nome FROM clienti AS c WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id);
```
