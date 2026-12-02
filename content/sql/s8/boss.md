---
title: "Boss: il magazzino in disordine"
type: boss
xp: 120
---

# Spiegazione
Il magazzino va sistemato. Scrivi **in ordine** le istruzioni di tutte e tre le fasi: ogni fase toglie una vita al boss.

# Esempio
```sql
-- un'istruzione per riga, terminata da ;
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
-- scrivi qui le istruzioni, una fase dopo l'altra
```

# Fase 1
Aggiungi il prodotto `elmo` (categoria `armi`, prezzo `30`) e un ordine di **Dea** (cliente 4) per **2** elmi il giorno `2026-01-15`. Suggerimento: l'elmo avrà id 6.

# Test 1
```sql
-- elmo aggiunto
SELECT COUNT(*) = 1 FROM prodotti WHERE nome = 'elmo' AND categoria = 'armi' AND prezzo IN (30, 27);
-- ordine di Dea
SELECT COUNT(*) = 1 FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE o.cliente_id = 4 AND p.nome = 'elmo' AND o.quantita = 2 AND o.giorno = '2026-01-15';
```

# Suggerimenti 1
1. Due `INSERT`: prima il prodotto, poi l'ordine.
2. `INSERT INTO ordini (cliente_id, prodotto_id, quantita, giorno) VALUES (4, 6, 2, '2026-01-15');`

# Fase 2
Saldi! Sconta del **10%** (prezzo × 0.9, arrotondato all'intero con `ROUND`) tutti i prodotti della categoria `armi`.

# Test 2
```sql
-- spada a 45
SELECT prezzo = 45 FROM prodotti WHERE nome = 'spada';
-- arco a 36
SELECT prezzo = 36 FROM prodotti WHERE nome = 'arco';
-- mappa invariata
SELECT prezzo = 12 FROM prodotti WHERE nome = 'mappa';
```

# Suggerimenti 2
1. `UPDATE … SET prezzo = ROUND(prezzo * 0.9) WHERE categoria = 'armi'`
2. Le pozioni e le mappe non sono armi.

# Fase 3
Cancella gli ordini con **quantità maggiore di 5** e poi i **clienti che non hanno più ordini**.

# Test 3
```sql
-- ordine grande cancellato
SELECT COUNT(*) = 0 FROM ordini WHERE quantita > 5;
-- Cid non ha più ordini ed è stato cancellato
SELECT COUNT(*) = 0 FROM clienti WHERE nome = 'Cid';
-- restano Ada, Bob e Dea
SELECT COUNT(*) = 3 FROM clienti;
```

# Suggerimenti 3
1. Prima `DELETE FROM ordini WHERE quantita > 5;`
2. Poi `DELETE FROM clienti WHERE id NOT IN (SELECT cliente_id FROM ordini);`

# Suggerimenti
1. Due `INSERT`: prima il prodotto, poi l'ordine.
2. `INSERT INTO ordini (cliente_id, prodotto_id, quantita, giorno) VALUES (4, 6, 2, '2026-01-15');`

# Soluzione
```sql
INSERT INTO prodotti (nome, categoria, prezzo) VALUES ('elmo', 'armi', 30);
INSERT INTO ordini (cliente_id, prodotto_id, quantita, giorno) VALUES (4, 6, 2, '2026-01-15');
UPDATE prodotti SET prezzo = ROUND(prezzo * 0.9) WHERE categoria = 'armi';
DELETE FROM ordini WHERE quantita > 5;
DELETE FROM clienti WHERE id NOT IN (SELECT cliente_id FROM ordini);
```
