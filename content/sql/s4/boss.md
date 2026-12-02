---
title: "Boss: il tesoriere del regno"
type: boss
xp: 120
---

# Spiegazione
Il tesoriere vuole tre riassunti sui giochi. Crea tre viste (`CREATE VIEW nome AS SELECT …;`).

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
Vista `riepilogo`: una riga con `quanti` (numero di giochi), `votati` (quanti hanno un voto) e `piu_caro` (prezzo massimo).

# Test 1
```sql
-- le colonne sono: quanti, votati, piu_caro
SELECT group_concat(name, ', ') = 'quanti, votati, piu_caro' FROM (SELECT name FROM pragma_table_info('riepilogo') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM riepilogo) = (SELECT COUNT(*) FROM (SELECT COUNT(*) AS quanti, COUNT(voto) AS votati, MAX(prezzo) AS piu_caro FROM giochi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM riepilogo EXCEPT SELECT * FROM (SELECT COUNT(*) AS quanti, COUNT(voto) AS votati, MAX(prezzo) AS piu_caro FROM giochi)) AND NOT EXISTS (SELECT * FROM (SELECT COUNT(*) AS quanti, COUNT(voto) AS votati, MAX(prezzo) AS piu_caro FROM giochi) EXCEPT SELECT * FROM riepilogo);
```

# Suggerimenti 1
1. `COUNT(voto)` non conta i NULL.
2. `SELECT COUNT(*) AS quanti, COUNT(voto) AS votati, MAX(prezzo) AS piu_caro FROM giochi`

# Fase 2
Vista `per_genere`: per ogni `genere`, quanti giochi (`giochi`) e il prezzo medio arrotondato a 2 decimali (`prezzo_medio`), dal genere con **più giochi** (a parità, per nome del genere).

# Test 2
```sql
-- le colonne sono: genere, giochi, prezzo_medio
SELECT group_concat(name, ', ') = 'genere, giochi, prezzo_medio' FROM (SELECT name FROM pragma_table_info('per_genere') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM per_genere) = (SELECT COUNT(*) FROM (SELECT genere, COUNT(*) AS giochi, ROUND(AVG(prezzo), 2) AS prezzo_medio FROM giochi GROUP BY genere ORDER BY giochi DESC, genere));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM per_genere EXCEPT SELECT * FROM (SELECT genere, COUNT(*) AS giochi, ROUND(AVG(prezzo), 2) AS prezzo_medio FROM giochi GROUP BY genere ORDER BY giochi DESC, genere)) AND NOT EXISTS (SELECT * FROM (SELECT genere, COUNT(*) AS giochi, ROUND(AVG(prezzo), 2) AS prezzo_medio FROM giochi GROUP BY genere ORDER BY giochi DESC, genere) EXCEPT SELECT * FROM per_genere);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(genere) || '|' || quote(giochi) || '|' || quote(prezzo_medio) AS k FROM per_genere)) = (SELECT group_concat(k, ';') FROM (SELECT quote(genere) || '|' || quote(giochi) || '|' || quote(prezzo_medio) AS k FROM (SELECT genere, COUNT(*) AS giochi, ROUND(AVG(prezzo), 2) AS prezzo_medio FROM giochi GROUP BY genere ORDER BY giochi DESC, genere)));
```

# Suggerimenti 2
1. `GROUP BY genere` e `ROUND(AVG(prezzo), 2)`.
2. `ORDER BY giochi DESC, genere`

# Fase 3
Vista `generi_ricchi`: i `genere` con **almeno 2** giochi e la somma dei prezzi (`incasso`), solo se l'incasso supera **50**.

# Test 3
```sql
-- le colonne sono: genere, incasso
SELECT group_concat(name, ', ') = 'genere, incasso' FROM (SELECT name FROM pragma_table_info('generi_ricchi') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM generi_ricchi) = (SELECT COUNT(*) FROM (SELECT genere, SUM(prezzo) AS incasso FROM giochi GROUP BY genere HAVING COUNT(*) >= 2 AND SUM(prezzo) > 50));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM generi_ricchi EXCEPT SELECT * FROM (SELECT genere, SUM(prezzo) AS incasso FROM giochi GROUP BY genere HAVING COUNT(*) >= 2 AND SUM(prezzo) > 50)) AND NOT EXISTS (SELECT * FROM (SELECT genere, SUM(prezzo) AS incasso FROM giochi GROUP BY genere HAVING COUNT(*) >= 2 AND SUM(prezzo) > 50) EXCEPT SELECT * FROM generi_ricchi);
```

# Suggerimenti 3
1. Entrambe le condizioni riguardano i gruppi: vanno in `HAVING`.
2. `HAVING COUNT(*) >= 2 AND SUM(prezzo) > 50`

# Suggerimenti
1. `COUNT(voto)` non conta i NULL.
2. `SELECT COUNT(*) AS quanti, COUNT(voto) AS votati, MAX(prezzo) AS piu_caro FROM giochi`

# Soluzione
```sql
CREATE VIEW riepilogo AS
SELECT COUNT(*) AS quanti, COUNT(voto) AS votati, MAX(prezzo) AS piu_caro FROM giochi;

CREATE VIEW per_genere AS
SELECT genere, COUNT(*) AS giochi, ROUND(AVG(prezzo), 2) AS prezzo_medio FROM giochi GROUP BY genere ORDER BY giochi DESC, genere;

CREATE VIEW generi_ricchi AS
SELECT genere, SUM(prezzo) AS incasso FROM giochi GROUP BY genere HAVING COUNT(*) >= 2 AND SUM(prezzo) > 50;
```
