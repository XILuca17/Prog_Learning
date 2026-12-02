---
title: "Unire due tabelle: JOIN"
type: code
xp: 25
---

# Spiegazione
`JOIN … ON …` affianca le righe di due tabelle quando la condizione è vera:

```sql
SELECT ordini.id, clienti.nome
FROM ordini
JOIN clienti ON clienti.id = ordini.cliente_id;
```

Per ogni ordine si cerca il cliente con lo stesso id. Quando due tabelle hanno colonne con lo stesso nome (`id`, `nome`) si scrive `tabella.colonna`.

# Esempio
```sql
SELECT ordini.id, prodotti.nome FROM ordini JOIN prodotti ON prodotti.id = ordini.prodotto_id;
```

# Esercizio
Mostra per ogni ordine il suo `id` e il **nome del cliente** (colonna `cliente`).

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
-- le colonne sono: id, cliente
SELECT group_concat(name, ', ') = 'id, cliente' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT ordini.id, clienti.nome AS cliente FROM ordini JOIN clienti ON clienti.id = ordini.cliente_id));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT ordini.id, clienti.nome AS cliente FROM ordini JOIN clienti ON clienti.id = ordini.cliente_id)) AND NOT EXISTS (SELECT * FROM (SELECT ordini.id, clienti.nome AS cliente FROM ordini JOIN clienti ON clienti.id = ordini.cliente_id) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. La condizione è `clienti.id = ordini.cliente_id`.
2. `SELECT ordini.id, clienti.nome AS cliente FROM ordini JOIN clienti ON clienti.id = ordini.cliente_id;`

# Soluzione
```sql
SELECT ordini.id, clienti.nome AS cliente FROM ordini JOIN clienti ON clienti.id = ordini.cliente_id;
```
