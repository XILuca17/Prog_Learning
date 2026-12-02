---
title: "Decidere con CASE"
type: code
xp: 25
---

# Spiegazione
`CASE` sceglie un valore in base a delle condizioni, come un "se… allora…":

```sql
SELECT nome,
  CASE
    WHEN livello >= 12 THEN 'esperto'
    WHEN livello >= 7 THEN 'medio'
    ELSE 'novizio'
  END AS grado
FROM eroi;
```

Le condizioni si controllano **in ordine**: vince la prima vera. `ELSE` vale quando nessuna è vera.

# Esempio
```sql
SELECT nome, CASE WHEN oro > 300 THEN 'ricco' ELSE 'normale' END AS stato FROM eroi;
```

# Esercizio
Mostra `nome` e `taglia`: `grande` se l'oro è **almeno 400**, `media` se è **almeno 100**, altrimenti `piccola`.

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
-- le colonne sono: nome, taglia
SELECT group_concat(name, ', ') = 'nome, taglia' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, CASE WHEN oro >= 400 THEN 'grande' WHEN oro >= 100 THEN 'media' ELSE 'piccola' END AS taglia FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, CASE WHEN oro >= 400 THEN 'grande' WHEN oro >= 100 THEN 'media' ELSE 'piccola' END AS taglia FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome, CASE WHEN oro >= 400 THEN 'grande' WHEN oro >= 100 THEN 'media' ELSE 'piccola' END AS taglia FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Metti prima la condizione più "alta" (≥ 400).
2. `CASE WHEN oro >= 400 THEN 'grande' WHEN oro >= 100 THEN 'media' ELSE 'piccola' END AS taglia`

# Soluzione
```sql
SELECT nome, CASE WHEN oro >= 400 THEN 'grande' WHEN oro >= 100 THEN 'media' ELSE 'piccola' END AS taglia FROM eroi;
```
