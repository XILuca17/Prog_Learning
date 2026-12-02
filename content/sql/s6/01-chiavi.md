---
title: "Tabelle collegate dalle chiavi"
type: code
xp: 25
---

# Spiegazione
I dati veri stanno in **più tabelle collegate**. Nel negozio:
- `clienti(id, nome, citta)` e `prodotti(id, nome, categoria, prezzo)`
- `ordini(id, cliente_id, prodotto_id, quantita, giorno)`

La colonna `id` è la **chiave primaria**: identifica ogni riga. In `ordini`, `cliente_id` contiene l'id di un cliente: è una **chiave esterna**, un "puntatore" a un'altra tabella.

Prima di unire le tabelle, guardiamo gli ordini da soli.

# Esempio
```sql
SELECT * FROM ordini WHERE quantita > 1;
```

# Esercizio
Mostra `id`, `cliente_id` e `quantita` degli ordini del cliente con **id 1** (Ada).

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
-- le colonne sono: id, cliente_id, quantita
SELECT group_concat(name, ', ') = 'id, cliente_id, quantita' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT id, cliente_id, quantita FROM ordini WHERE cliente_id = 1));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT id, cliente_id, quantita FROM ordini WHERE cliente_id = 1)) AND NOT EXISTS (SELECT * FROM (SELECT id, cliente_id, quantita FROM ordini WHERE cliente_id = 1) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Il filtro è sulla chiave esterna: `cliente_id = 1`.
2. `SELECT id, cliente_id, quantita FROM ordini WHERE cliente_id = 1;`

# Soluzione
```sql
SELECT id, cliente_id, quantita FROM ordini WHERE cliente_id = 1;
```
