---
title: "Boss: la bacheca delle missioni"
type: boss
xp: 120
---

# Spiegazione
Per sconfiggere il boss crea tre viste (`CREATE VIEW nome AS SELECT …;`) con i filtri giusti.

# Esempio
```sql
CREATE VIEW esempio AS
SELECT nome FROM eroi;
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Leggi l'obiettivo della fase attuale nella lista qui sotto.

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
-- crea qui le tue viste
```

# Fase 1
Vista `ricchi_di_roma`: `nome` e `oro` degli eroi di **Roma** con **più di 300** d'oro.

# Test 1
```sql
-- le colonne sono: nome, oro
SELECT group_concat(name, ', ') = 'nome, oro' FROM (SELECT name FROM pragma_table_info('ricchi_di_roma') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM ricchi_di_roma) = (SELECT COUNT(*) FROM (SELECT nome, oro FROM eroi WHERE citta = 'Roma' AND oro > 300));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM ricchi_di_roma EXCEPT SELECT * FROM (SELECT nome, oro FROM eroi WHERE citta = 'Roma' AND oro > 300)) AND NOT EXISTS (SELECT * FROM (SELECT nome, oro FROM eroi WHERE citta = 'Roma' AND oro > 300) EXCEPT SELECT * FROM ricchi_di_roma);
```

# Suggerimenti 1
1. Due condizioni unite da `AND`.
2. `WHERE citta = 'Roma' AND oro > 300`

# Fase 2
Vista `reclute`: il `nome` degli eroi con livello **da 3 a 8** compresi, ma **non** guerrieri.

# Test 2
```sql
-- le colonne sono: nome
SELECT group_concat(name, ', ') = 'nome' FROM (SELECT name FROM pragma_table_info('reclute') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM reclute) = (SELECT COUNT(*) FROM (SELECT nome FROM eroi WHERE livello BETWEEN 3 AND 8 AND classe <> 'guerriero'));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM reclute EXCEPT SELECT * FROM (SELECT nome FROM eroi WHERE livello BETWEEN 3 AND 8 AND classe <> 'guerriero')) AND NOT EXISTS (SELECT * FROM (SELECT nome FROM eroi WHERE livello BETWEEN 3 AND 8 AND classe <> 'guerriero') EXCEPT SELECT * FROM reclute);
```

# Suggerimenti 2
1. Usa `BETWEEN` per il livello.
2. `WHERE livello BETWEEN 3 AND 8 AND classe <> 'guerriero'`

# Fase 3
Vista `nomi_con_a`: `nome` e `citta` degli eroi il cui nome **contiene** la lettera `a` e che vivono a `Roma` o `Torino`.

# Test 3
```sql
-- le colonne sono: nome, citta
SELECT group_concat(name, ', ') = 'nome, citta' FROM (SELECT name FROM pragma_table_info('nomi_con_a') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM nomi_con_a) = (SELECT COUNT(*) FROM (SELECT nome, citta FROM eroi WHERE nome LIKE '%a%' AND citta IN ('Roma', 'Torino')));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM nomi_con_a EXCEPT SELECT * FROM (SELECT nome, citta FROM eroi WHERE nome LIKE '%a%' AND citta IN ('Roma', 'Torino'))) AND NOT EXISTS (SELECT * FROM (SELECT nome, citta FROM eroi WHERE nome LIKE '%a%' AND citta IN ('Roma', 'Torino')) EXCEPT SELECT * FROM nomi_con_a);
```

# Suggerimenti 3
1. "Contiene a" → `LIKE '%a%'`.
2. Aggiungi `AND citta IN ('Roma', 'Torino')`

# Suggerimenti
1. Due condizioni unite da `AND`.
2. `WHERE citta = 'Roma' AND oro > 300`

# Soluzione
```sql
CREATE VIEW ricchi_di_roma AS
SELECT nome, oro FROM eroi WHERE citta = 'Roma' AND oro > 300;

CREATE VIEW reclute AS
SELECT nome FROM eroi WHERE livello BETWEEN 3 AND 8 AND classe <> 'guerriero';

CREATE VIEW nomi_con_a AS
SELECT nome, citta FROM eroi WHERE nome LIKE '%a%' AND citta IN ('Roma', 'Torino');
```
