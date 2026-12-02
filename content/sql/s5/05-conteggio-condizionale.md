---
title: "Contare con una condizione"
type: code
xp: 25
---

# Spiegazione
Un trucco utilissimo: `SUM(CASE WHEN … THEN 1 ELSE 0 END)` conta le righe che rispettano una condizione, **dentro ogni gruppo**:

```sql
SELECT citta,
  SUM(CASE WHEN classe = 'guerriero' THEN 1 ELSE 0 END) AS guerrieri
FROM eroi
GROUP BY citta;
```

# Esempio
```sql
SELECT SUM(CASE WHEN oro > 100 THEN 1 ELSE 0 END) AS benestanti FROM eroi;
```

# Esercizio
Per ogni `classe`, mostra quanti eroi hanno livello **almeno 10** (colonna `esperti`) e quanti **meno di 10** (colonna `novizi`).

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
-- le colonne sono: classe, esperti, novizi
SELECT group_concat(name, ', ') = 'classe, esperti, novizi' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT classe, SUM(CASE WHEN livello >= 10 THEN 1 ELSE 0 END) AS esperti, SUM(CASE WHEN livello < 10 THEN 1 ELSE 0 END) AS novizi FROM eroi GROUP BY classe));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT classe, SUM(CASE WHEN livello >= 10 THEN 1 ELSE 0 END) AS esperti, SUM(CASE WHEN livello < 10 THEN 1 ELSE 0 END) AS novizi FROM eroi GROUP BY classe)) AND NOT EXISTS (SELECT * FROM (SELECT classe, SUM(CASE WHEN livello >= 10 THEN 1 ELSE 0 END) AS esperti, SUM(CASE WHEN livello < 10 THEN 1 ELSE 0 END) AS novizi FROM eroi GROUP BY classe) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Due `SUM(CASE …)`, uno per colonna, e `GROUP BY classe`.
2. `SUM(CASE WHEN livello >= 10 THEN 1 ELSE 0 END) AS esperti`

# Soluzione
```sql
SELECT classe, SUM(CASE WHEN livello >= 10 THEN 1 ELSE 0 END) AS esperti, SUM(CASE WHEN livello < 10 THEN 1 ELSE 0 END) AS novizi FROM eroi GROUP BY classe;
```
