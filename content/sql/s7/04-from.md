---
title: "Una sottoquery come tabella"
type: code
xp: 25
---

# Spiegazione
Una sottoquery nel `FROM` diventa una **tabella temporanea**, a cui serve un alias:

```sql
SELECT MAX(totale) AS record
FROM (SELECT classe, SUM(oro) AS totale FROM eroi GROUP BY classe) AS t;
```

Così puoi fare un riassunto **di un riassunto**.

# Esempio
```sql
SELECT AVG(n) AS media FROM (SELECT citta, COUNT(*) AS n FROM eroi GROUP BY citta) AS t;
```

# Esercizio
Calcola la **media** (colonna `media`) del numero di eroi per classe: prima conta gli eroi di ogni classe, poi fai la media di quei conteggi.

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
-- le colonne sono: media
SELECT group_concat(name, ', ') = 'media' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT AVG(quanti) AS media FROM (SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe) AS t));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT AVG(quanti) AS media FROM (SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe) AS t)) AND NOT EXISTS (SELECT * FROM (SELECT AVG(quanti) AS media FROM (SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe) AS t) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. La sottoquery è `SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe`.
2. `SELECT AVG(quanti) AS media FROM (…) AS t;`

# Soluzione
```sql
SELECT AVG(quanti) AS media FROM (SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe) AS t;
```
