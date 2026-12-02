---
title: "Filtrare i gruppi: HAVING"
type: code
xp: 25
---

# Spiegazione
`WHERE` filtra le **righe** prima di raggruppare. Per filtrare i **gruppi** dopo l'aggregazione si usa `HAVING`:

```sql
SELECT classe, COUNT(*) AS quanti
FROM eroi
GROUP BY classe
HAVING COUNT(*) >= 2;
```

Restano solo le classi con almeno 2 eroi.

# Esempio
```sql
SELECT citta, SUM(oro) AS tot FROM eroi GROUP BY citta HAVING SUM(oro) > 400;
```

# Esercizio
Mostra le classi (`classe`) il cui oro **totale** (colonna `oro_totale`) supera **500**.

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
-- le colonne sono: classe, oro_totale
SELECT group_concat(name, ', ') = 'classe, oro_totale' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe HAVING SUM(oro) > 500));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe HAVING SUM(oro) > 500)) AND NOT EXISTS (SELECT * FROM (SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe HAVING SUM(oro) > 500) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. La condizione riguarda una somma: va in `HAVING`, non in `WHERE`.
2. `GROUP BY classe HAVING SUM(oro) > 500`

# Soluzione
```sql
SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe HAVING SUM(oro) > 500;
```
