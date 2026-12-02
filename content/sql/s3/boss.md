---
title: "Boss: la classifica della gilda"
type: boss
xp: 120
---

# Spiegazione
Il boss custodisce l'archivio dei giochi. Crea tre viste (`CREATE VIEW nome AS SELECT …;`). Attenzione: alcuni giochi non hanno voto (`NULL`).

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
Vista `piu_recenti`: `titolo` e `anno` dei **3 giochi più recenti** (dal più nuovo).

# Test 1
```sql
-- le colonne sono: titolo, anno
SELECT group_concat(name, ', ') = 'titolo, anno' FROM (SELECT name FROM pragma_table_info('piu_recenti') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM piu_recenti) = (SELECT COUNT(*) FROM (SELECT titolo, anno FROM giochi ORDER BY anno DESC LIMIT 3));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM piu_recenti EXCEPT SELECT * FROM (SELECT titolo, anno FROM giochi ORDER BY anno DESC LIMIT 3)) AND NOT EXISTS (SELECT * FROM (SELECT titolo, anno FROM giochi ORDER BY anno DESC LIMIT 3) EXCEPT SELECT * FROM piu_recenti);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(titolo) || '|' || quote(anno) AS k FROM piu_recenti)) = (SELECT group_concat(k, ';') FROM (SELECT quote(titolo) || '|' || quote(anno) AS k FROM (SELECT titolo, anno FROM giochi ORDER BY anno DESC LIMIT 3)));
```

# Suggerimenti 1
1. Ordina per anno decrescente e limita.
2. `ORDER BY anno DESC LIMIT 3`

# Fase 2
Vista `senza_voto`: il `titolo` dei giochi senza voto, in ordine alfabetico.

# Test 2
```sql
-- le colonne sono: titolo
SELECT group_concat(name, ', ') = 'titolo' FROM (SELECT name FROM pragma_table_info('senza_voto') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM senza_voto) = (SELECT COUNT(*) FROM (SELECT titolo FROM giochi WHERE voto IS NULL ORDER BY titolo));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM senza_voto EXCEPT SELECT * FROM (SELECT titolo FROM giochi WHERE voto IS NULL ORDER BY titolo)) AND NOT EXISTS (SELECT * FROM (SELECT titolo FROM giochi WHERE voto IS NULL ORDER BY titolo) EXCEPT SELECT * FROM senza_voto);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(titolo) AS k FROM senza_voto)) = (SELECT group_concat(k, ';') FROM (SELECT quote(titolo) AS k FROM (SELECT titolo FROM giochi WHERE voto IS NULL ORDER BY titolo)));
```

# Suggerimenti 2
1. `IS NULL`, non `= NULL`.
2. `WHERE voto IS NULL ORDER BY titolo`

# Fase 3
Vista `catalogo`: `titolo`, `prezzo` e `voto` (con **0** al posto dei voti mancanti), ordinati per prezzo **crescente** e a parità per titolo.

# Test 3
```sql
-- le colonne sono: titolo, prezzo, voto
SELECT group_concat(name, ', ') = 'titolo, prezzo, voto' FROM (SELECT name FROM pragma_table_info('catalogo') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM catalogo) = (SELECT COUNT(*) FROM (SELECT titolo, prezzo, COALESCE(voto, 0) AS voto FROM giochi ORDER BY prezzo, titolo));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM catalogo EXCEPT SELECT * FROM (SELECT titolo, prezzo, COALESCE(voto, 0) AS voto FROM giochi ORDER BY prezzo, titolo)) AND NOT EXISTS (SELECT * FROM (SELECT titolo, prezzo, COALESCE(voto, 0) AS voto FROM giochi ORDER BY prezzo, titolo) EXCEPT SELECT * FROM catalogo);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(titolo) || '|' || quote(prezzo) || '|' || quote(voto) AS k FROM catalogo)) = (SELECT group_concat(k, ';') FROM (SELECT quote(titolo) || '|' || quote(prezzo) || '|' || quote(voto) AS k FROM (SELECT titolo, prezzo, COALESCE(voto, 0) AS voto FROM giochi ORDER BY prezzo, titolo)));
```

# Suggerimenti 3
1. `COALESCE(voto, 0) AS voto`
2. `ORDER BY prezzo, titolo`

# Suggerimenti
1. Ordina per anno decrescente e limita.
2. `ORDER BY anno DESC LIMIT 3`

# Soluzione
```sql
CREATE VIEW piu_recenti AS
SELECT titolo, anno FROM giochi ORDER BY anno DESC LIMIT 3;

CREATE VIEW senza_voto AS
SELECT titolo FROM giochi WHERE voto IS NULL ORDER BY titolo;

CREATE VIEW catalogo AS
SELECT titolo, prezzo, COALESCE(voto, 0) AS voto FROM giochi ORDER BY prezzo, titolo;
```
