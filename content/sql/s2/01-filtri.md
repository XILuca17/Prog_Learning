---
title: DISTINCT, IN, BETWEEN, LIKE
type: code
xp: 25
---

# Spiegazione
Altri modi per filtrare e pulire i risultati:

- `SELECT DISTINCT genere FROM giochi` → valori senza ripetizioni
- `WHERE genere IN ('corse', 'party')` → uguale a uno dei valori della lista
- `WHERE anno BETWEEN 2020 AND 2022` → intervallo **compresi** gli estremi
- `WHERE titolo LIKE 'Pixel%'` → `%` = qualsiasi sequenza, `_` = un solo carattere
- `NOT` si può mettere davanti: `NOT IN`, `NOT LIKE`, `NOT BETWEEN`

# Esempio
```sql
SELECT titolo FROM giochi WHERE titolo LIKE '%Quest%' AND anno BETWEEN 2018 AND 2020;
```

# Esercizio
Trova il **titolo** dei giochi di genere `avventura` o `gdr`, usciti **tra il 2020 e il 2023** compresi, ordinati per anno.

# Dati
```sql
CREATE TABLE giochi (id INTEGER PRIMARY KEY, titolo TEXT, genere TEXT, anno INTEGER, prezzo REAL, voto INTEGER);
INSERT INTO giochi VALUES
  (1, 'Pixel Quest', 'avventura', 2019, 19.99, 8),
  (2, 'Byte Racer', 'corse', 2021, 29.99, 7),
  (3, 'Code Dungeon', 'avventura', 2023, 24.99, NULL),
  (4, 'Slime Party', 'party', 2020, 9.99, 6),
  (5, 'Dragon Bits', 'gdr', 2022, 39.99, 9),
  (6, 'Pixel Quest 2', 'avventura', 2024, 29.99, 9),
  (7, 'Retro Kart', 'corse', 2018, 14.99, NULL);
```

# Codice
```sql
-- scrivi qui

```

# Test
```sql
-- due giochi
SELECT COUNT(*) = 2 FROM risultato;
-- Dragon Bits e Code Dungeon, in ordine di anno
SELECT group_concat(titolo, ',') = 'Dragon Bits,Code Dungeon' FROM risultato;
-- una sola colonna
SELECT COUNT(*) = 1 FROM pragma_table_info('risultato');
```

# Suggerimenti
1. `WHERE genere IN ('avventura', 'gdr')`
2. `AND anno BETWEEN 2020 AND 2023`
3. `ORDER BY anno`

# Soluzione
```sql
SELECT titolo
FROM giochi
WHERE genere IN ('avventura', 'gdr') AND anno BETWEEN 2020 AND 2023
ORDER BY anno;
```
