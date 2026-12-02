---
title: "Somma e media: SUM e AVG"
type: code
xp: 25
---

# Spiegazione
- `SUM(colonna)` → la **somma** dei valori
- `AVG(colonna)` → la **media** (average)

```sql
SELECT SUM(oro) AS tesoro FROM eroi;
SELECT AVG(livello) AS livello_medio FROM eroi;
```

# Esempio
```sql
SELECT SUM(oro) AS oro_maghe FROM eroi WHERE classe = 'maga';
```

# Esercizio
Mostra, in una sola riga, la **somma** dell'oro (colonna `totale`) e la **media** dei livelli (colonna `media`) di tutti gli eroi.

# Dati
```sql
CREATE TABLE eroi (id INTEGER PRIMARY KEY, nome TEXT, classe TEXT, livello INTEGER, oro INTEGER, citta TEXT);
INSERT INTO eroi VALUES
  (1, 'Ada', 'maga', 12, 340, 'Roma'),
  (2, 'Brando', 'guerriero', 8, 120, 'Milano'),
  (3, 'Cleo', 'ladra', 15, 990, 'Roma'),
  (4, 'Dario', 'guerriero', 3, 15, 'Napoli'),
  (5, 'Elsa', 'maga', 7, 210, NULL),
  (6, 'Fabio', 'chierico', 10, 75, 'Milano'),
  (7, 'Gaia', 'ladra', 5, 450, 'Torino'),
  (8, 'Ivo', 'guerriero', 12, 300, NULL);
```

# Codice
```sql
-- scrivi qui la tua query

```

# Test
```sql
-- le colonne sono: totale, media
SELECT group_concat(name, ', ') = 'totale, media' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT SUM(oro) AS totale, AVG(livello) AS media FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT SUM(oro) AS totale, AVG(livello) AS media FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT SUM(oro) AS totale, AVG(livello) AS media FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Puoi mettere più funzioni nello stesso `SELECT`, separate da virgole.
2. `SELECT SUM(oro) AS totale, AVG(livello) AS media FROM eroi;`

# Soluzione
```sql
SELECT SUM(oro) AS totale, AVG(livello) AS media FROM eroi;
```
