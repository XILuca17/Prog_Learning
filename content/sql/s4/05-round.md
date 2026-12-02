---
title: "Arrotondare: ROUND"
type: code
xp: 25
---

# Spiegazione
Le medie hanno spesso tanti decimali. `ROUND(valore, cifre)` arrotonda:

```sql
SELECT ROUND(AVG(prezzo), 2) AS prezzo_medio FROM giochi;
```

`ROUND(x)` senza cifre arrotonda all'intero (con un `.0` finale).

# Esempio
```sql
SELECT ROUND(19.987, 1) AS arrotondato;
```

# Esercizio
Mostra il **prezzo medio** dei giochi arrotondato a **1 decimale**, in una colonna `media`.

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
  (7, 'Retro Kart', 'corse', 2018, 14.99, NULL),
  (8, 'Bit Farm', 'simulazione', 2021, 19.99, 7);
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
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT ROUND(AVG(prezzo), 1) AS media FROM giochi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT ROUND(AVG(prezzo), 1) AS media FROM giochi)) AND NOT EXISTS (SELECT * FROM (SELECT ROUND(AVG(prezzo), 1) AS media FROM giochi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Prima calcoli la media, poi la arrotondi: `ROUND(AVG(...), 1)`.
2. `SELECT ROUND(AVG(prezzo), 1) AS media FROM giochi;`

# Soluzione
```sql
SELECT ROUND(AVG(prezzo), 1) AS media FROM giochi;
```
