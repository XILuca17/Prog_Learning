---
title: "Contare le righe: COUNT(*)"
type: code
xp: 25
---

# Spiegazione
Le **funzioni di aggregazione** riassumono tante righe in **un solo valore**. La più semplice è `COUNT(*)`, che conta le righe:

```sql
SELECT COUNT(*) AS quanti FROM eroi;
```

Funziona anche con `WHERE`: conta solo le righe rimaste.

# Esempio
```sql
SELECT COUNT(*) AS romani FROM eroi WHERE citta = 'Roma';
```

# Esercizio
Conta quanti eroi sono **guerrieri**: una sola colonna chiamata `guerrieri`.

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
-- le colonne sono: guerrieri
SELECT group_concat(name, ', ') = 'guerrieri' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT COUNT(*) AS guerrieri FROM eroi WHERE classe = 'guerriero'));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT COUNT(*) AS guerrieri FROM eroi WHERE classe = 'guerriero')) AND NOT EXISTS (SELECT * FROM (SELECT COUNT(*) AS guerrieri FROM eroi WHERE classe = 'guerriero') EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Prima filtra con `WHERE`, `COUNT(*)` conta ciò che resta.
2. `SELECT COUNT(*) AS guerrieri FROM eroi WHERE classe = 'guerriero';`

# Soluzione
```sql
SELECT COUNT(*) AS guerrieri FROM eroi WHERE classe = 'guerriero';
```
