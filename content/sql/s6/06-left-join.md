---
title: "Tenere anche chi non ha corrispondenze: LEFT JOIN"
type: code
xp: 25
---

# Spiegazione
Il `JOIN` normale tiene solo le righe che **trovano** un abbinamento: Dea non ha mai ordinato, quindi sparisce.

`LEFT JOIN` tiene **tutte** le righe della tabella di sinistra; dove manca l'abbinamento, le colonne dell'altra tabella valgono `NULL`:

```sql
SELECT c.nome, o.id
FROM clienti AS c
LEFT JOIN ordini AS o ON o.cliente_id = c.id;
```

# Esempio
```sql
SELECT p.nome, o.id FROM prodotti AS p LEFT JOIN ordini AS o ON o.prodotto_id = p.id;
```

# Esercizio
Mostra **tutti** i clienti (`cliente`) con il **numero dei loro ordini** (`ordini`): Dea deve comparire con 0.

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
-- le colonne sono: cliente, ordini
SELECT group_concat(name, ', ') = 'cliente, ordini' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT c.nome AS cliente, COUNT(o.id) AS ordini FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT c.nome AS cliente, COUNT(o.id) AS ordini FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome)) AND NOT EXISTS (SELECT * FROM (SELECT c.nome AS cliente, COUNT(o.id) AS ordini FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Parti da `clienti` e usa `LEFT JOIN ordini`.
2. `COUNT(o.id)` non conta i NULL: per Dea fa 0. Con `COUNT(*)` farebbe 1!

# Soluzione
```sql
SELECT c.nome AS cliente, COUNT(o.id) AS ordini FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome;
```
