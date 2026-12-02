---
title: "Il più piccolo e il più grande: MIN e MAX"
type: code
xp: 25
---

# Spiegazione
- `MIN(colonna)` → il valore più piccolo
- `MAX(colonna)` → il valore più grande

```sql
SELECT MIN(livello) AS minimo, MAX(livello) AS massimo FROM eroi;
```

# Esempio
```sql
SELECT MAX(oro) AS piu_ricco FROM eroi WHERE citta = 'Milano';
```

# Esercizio
Mostra l'oro **minimo** (colonna `minimo`) e **massimo** (colonna `massimo`) tra i **guerrieri**.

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
-- le colonne sono: minimo, massimo
SELECT group_concat(name, ', ') = 'minimo, massimo' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT MIN(oro) AS minimo, MAX(oro) AS massimo FROM eroi WHERE classe = 'guerriero'));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT MIN(oro) AS minimo, MAX(oro) AS massimo FROM eroi WHERE classe = 'guerriero')) AND NOT EXISTS (SELECT * FROM (SELECT MIN(oro) AS minimo, MAX(oro) AS massimo FROM eroi WHERE classe = 'guerriero') EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Filtra i guerrieri con `WHERE`.
2. `SELECT MIN(oro) AS minimo, MAX(oro) AS massimo FROM eroi WHERE …`

# Soluzione
```sql
SELECT MIN(oro) AS minimo, MAX(oro) AS massimo FROM eroi WHERE classe = 'guerriero';
```
