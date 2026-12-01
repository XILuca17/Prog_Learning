---
title: CASE WHEN
type: fill
xp: 25
---

# Spiegazione
`CASE` è l'`if` di SQL: calcola un valore diverso a seconda delle condizioni, riga per riga.

```sql
SELECT titolo,
  CASE
    WHEN prezzo < 15 THEN 'economico'
    WHEN prezzo < 30 THEN 'medio'
    ELSE 'caro'
  END AS fascia
FROM giochi;
```

Le condizioni sono provate in ordine e vince la prima vera. Si può usare `CASE` anche dentro `ORDER BY`, `SUM(...)` e `GROUP BY`.

# Esempio
```sql
SELECT SUM(CASE WHEN voto >= 8 THEN 1 ELSE 0 END) AS capolavori FROM giochi;
```

# Esercizio
Completa la query che assegna a ogni gioco un'**epoca**: `'classico'` prima del 2020, `'moderno'` dal 2020 al 2022, `'nuovo'` dopo il 2022. Mostra `titolo` ed `epoca`, ordinati per anno.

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
SELECT titolo,
  ___
    WHEN anno < 2020 ___ 'classico'
    WHEN anno <= 2022 THEN 'moderno'
    ___ 'nuovo'
  ___ AS epoca
FROM giochi
ORDER BY anno;
```

# Test
```sql
-- sette righe
SELECT COUNT(*) = 7 FROM risultato;
-- due classici
SELECT COUNT(*) = 2 FROM risultato WHERE epoca = 'classico';
-- Code Dungeon è nuovo
SELECT epoca = 'nuovo' FROM risultato WHERE titolo = 'Code Dungeon';
-- Dragon Bits è moderno
SELECT epoca = 'moderno' FROM risultato WHERE titolo = 'Dragon Bits';
```

# Suggerimenti
1. L'espressione si apre con `CASE` e si chiude con `END`.
2. Ogni condizione `WHEN` è seguita da `THEN`.
3. Il caso "tutti gli altri" si scrive con `ELSE`.

# Soluzione
```sql
SELECT titolo,
  CASE
    WHEN anno < 2020 THEN 'classico'
    WHEN anno <= 2022 THEN 'moderno'
    ELSE 'nuovo'
  END AS epoca
FROM giochi
ORDER BY anno;
```
