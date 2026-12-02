---
title: "Una classifica per gruppo: PARTITION BY"
type: code
xp: 25
---

# Spiegazione
`PARTITION BY` divide le righe in gruppi e la funzione finestra **riparte da capo** in ogni gruppo:

```sql
SELECT classe, nome, oro,
  RANK() OVER (PARTITION BY classe ORDER BY oro DESC) AS pos
FROM eroi;
```

Ogni classe ha la sua classifica. Funziona anche con gli aggregati: `SUM(oro) OVER (PARTITION BY classe)`.

# Esempio
```sql
SELECT nome, classe, SUM(oro) OVER (PARTITION BY classe) AS oro_classe FROM eroi;
```

# Esercizio
Trova l'eroe **più ricco di ogni classe**: mostra `classe`, `nome` e `oro`, usando `ROW_NUMBER() OVER (PARTITION BY classe ORDER BY oro DESC)` in una sottoquery o `WITH`.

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
-- le colonne sono: classe, nome, oro
SELECT group_concat(name, ', ') = 'classe, nome, oro' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (WITH r AS (SELECT classe, nome, oro, ROW_NUMBER() OVER (PARTITION BY classe ORDER BY oro DESC) AS pos FROM eroi) SELECT classe, nome, oro FROM r WHERE pos = 1));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (WITH r AS (SELECT classe, nome, oro, ROW_NUMBER() OVER (PARTITION BY classe ORDER BY oro DESC) AS pos FROM eroi) SELECT classe, nome, oro FROM r WHERE pos = 1)) AND NOT EXISTS (SELECT * FROM (WITH r AS (SELECT classe, nome, oro, ROW_NUMBER() OVER (PARTITION BY classe ORDER BY oro DESC) AS pos FROM eroi) SELECT classe, nome, oro FROM r WHERE pos = 1) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Numera gli eroi dentro ogni classe, dal più ricco.
2. Poi tieni solo `pos = 1` (non puoi usare una funzione finestra direttamente in `WHERE`).

# Soluzione
```sql
WITH r AS (SELECT classe, nome, oro, ROW_NUMBER() OVER (PARTITION BY classe ORDER BY oro DESC) AS pos FROM eroi) SELECT classe, nome, oro FROM r WHERE pos = 1;
```
