---
title: "Boss: lo scriba dei titoli"
type: boss
xp: 120
---

# Spiegazione
Lo scriba vuole tre elenchi ben formattati. Crea tre viste (`CREATE VIEW nome AS SELECT …;`).

# Esempio
```sql
CREATE VIEW esempio AS
SELECT nome FROM eroi;
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Leggi l'obiettivo della fase attuale nella lista qui sotto.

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
-- crea qui le tue viste
```

# Fase 1
Vista `etichette`: una colonna `etichetta` come `PIXEL QUEST (2019)`: titolo in maiuscolo, spazio, anno tra parentesi.

# Test 1
```sql
-- le colonne sono: etichetta
SELECT group_concat(name, ', ') = 'etichetta' FROM (SELECT name FROM pragma_table_info('etichette') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM etichette) = (SELECT COUNT(*) FROM (SELECT UPPER(titolo) || ' (' || anno || ')' AS etichetta FROM giochi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM etichette EXCEPT SELECT * FROM (SELECT UPPER(titolo) || ' (' || anno || ')' AS etichetta FROM giochi)) AND NOT EXISTS (SELECT * FROM (SELECT UPPER(titolo) || ' (' || anno || ')' AS etichetta FROM giochi) EXCEPT SELECT * FROM etichette);
```

# Suggerimenti 1
1. `UPPER(titolo)` e `||`.
2. `UPPER(titolo) || ' (' || anno || ')' AS etichetta`

# Fase 2
Vista `fasce`: `titolo` e `fascia`: `economico` se il prezzo è sotto 15, `normale` fino a 30 compreso, altrimenti `premium`.

# Test 2
```sql
-- le colonne sono: titolo, fascia
SELECT group_concat(name, ', ') = 'titolo, fascia' FROM (SELECT name FROM pragma_table_info('fasce') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM fasce) = (SELECT COUNT(*) FROM (SELECT titolo, CASE WHEN prezzo < 15 THEN 'economico' WHEN prezzo <= 30 THEN 'normale' ELSE 'premium' END AS fascia FROM giochi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM fasce EXCEPT SELECT * FROM (SELECT titolo, CASE WHEN prezzo < 15 THEN 'economico' WHEN prezzo <= 30 THEN 'normale' ELSE 'premium' END AS fascia FROM giochi)) AND NOT EXISTS (SELECT * FROM (SELECT titolo, CASE WHEN prezzo < 15 THEN 'economico' WHEN prezzo <= 30 THEN 'normale' ELSE 'premium' END AS fascia FROM giochi) EXCEPT SELECT * FROM fasce);
```

# Suggerimenti 2
1. Usa `CASE` con due `WHEN` e un `ELSE`.
2. `CASE WHEN prezzo < 15 THEN 'economico' WHEN prezzo <= 30 THEN 'normale' ELSE 'premium' END`

# Fase 3
Vista `qualita`: per ogni `genere`, quanti giochi hanno voto **almeno 8** (`belli`) e quanti non hanno voto (`da_votare`).

# Test 3
```sql
-- le colonne sono: genere, belli, da_votare
SELECT group_concat(name, ', ') = 'genere, belli, da_votare' FROM (SELECT name FROM pragma_table_info('qualita') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM qualita) = (SELECT COUNT(*) FROM (SELECT genere, SUM(CASE WHEN voto >= 8 THEN 1 ELSE 0 END) AS belli, SUM(CASE WHEN voto IS NULL THEN 1 ELSE 0 END) AS da_votare FROM giochi GROUP BY genere));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM qualita EXCEPT SELECT * FROM (SELECT genere, SUM(CASE WHEN voto >= 8 THEN 1 ELSE 0 END) AS belli, SUM(CASE WHEN voto IS NULL THEN 1 ELSE 0 END) AS da_votare FROM giochi GROUP BY genere)) AND NOT EXISTS (SELECT * FROM (SELECT genere, SUM(CASE WHEN voto >= 8 THEN 1 ELSE 0 END) AS belli, SUM(CASE WHEN voto IS NULL THEN 1 ELSE 0 END) AS da_votare FROM giochi GROUP BY genere) EXCEPT SELECT * FROM qualita);
```

# Suggerimenti 3
1. Due `SUM(CASE …)` con `GROUP BY genere`.
2. `SUM(CASE WHEN voto IS NULL THEN 1 ELSE 0 END) AS da_votare`

# Suggerimenti
1. `UPPER(titolo)` e `||`.
2. `UPPER(titolo) || ' (' || anno || ')' AS etichetta`

# Soluzione
```sql
CREATE VIEW etichette AS
SELECT UPPER(titolo) || ' (' || anno || ')' AS etichetta FROM giochi;

CREATE VIEW fasce AS
SELECT titolo, CASE WHEN prezzo < 15 THEN 'economico' WHEN prezzo <= 30 THEN 'normale' ELSE 'premium' END AS fascia FROM giochi;

CREATE VIEW qualita AS
SELECT genere, SUM(CASE WHEN voto >= 8 THEN 1 ELSE 0 END) AS belli, SUM(CASE WHEN voto IS NULL THEN 1 ELSE 0 END) AS da_votare FROM giochi GROUP BY genere;
```
