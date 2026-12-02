---
title: "Boss: il censimento del villaggio"
type: boss
xp: 120
---

# Spiegazione
Il Re del villaggio vuole tre rapporti. Ognuno va salvato come **vista**: una query con un nome, che si crea così:

```sql
CREATE VIEW nome_vista AS
SELECT ...;
```

Scrivi le tre viste una sotto l'altra: ogni vista è una "vita" del boss.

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
Crea la vista `rubrica` con le colonne `eroe` (il nome) e `luogo` (la città) di tutti gli eroi.

# Test 1
```sql
-- le colonne sono: eroe, luogo
SELECT group_concat(name, ', ') = 'eroe, luogo' FROM (SELECT name FROM pragma_table_info('rubrica') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM rubrica) = (SELECT COUNT(*) FROM (SELECT nome AS eroe, citta AS luogo FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM rubrica EXCEPT SELECT * FROM (SELECT nome AS eroe, citta AS luogo FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome AS eroe, citta AS luogo FROM eroi) EXCEPT SELECT * FROM rubrica);
```

# Suggerimenti 1
1. Usa `AS` per rinominare.
2. `CREATE VIEW rubrica AS SELECT nome AS eroe, citta AS luogo FROM eroi;`

# Fase 2
Crea la vista `tasse` con `nome` e `tassa`: un decimo dell'oro (`oro / 10`).

# Test 2
```sql
-- le colonne sono: nome, tassa
SELECT group_concat(name, ', ') = 'nome, tassa' FROM (SELECT name FROM pragma_table_info('tasse') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM tasse) = (SELECT COUNT(*) FROM (SELECT nome, oro / 10 AS tassa FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM tasse EXCEPT SELECT * FROM (SELECT nome, oro / 10 AS tassa FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome, oro / 10 AS tassa FROM eroi) EXCEPT SELECT * FROM tasse);
```

# Suggerimenti 2
1. Il calcolo è `oro / 10`.
2. `CREATE VIEW tasse AS SELECT nome, oro / 10 AS tassa FROM eroi;`

# Fase 3
Crea la vista `mestieri` con l'elenco delle classi **senza doppioni** (colonna `classe`).

# Test 3
```sql
-- le colonne sono: classe
SELECT group_concat(name, ', ') = 'classe' FROM (SELECT name FROM pragma_table_info('mestieri') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM mestieri) = (SELECT COUNT(*) FROM (SELECT DISTINCT classe FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM mestieri EXCEPT SELECT * FROM (SELECT DISTINCT classe FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT DISTINCT classe FROM eroi) EXCEPT SELECT * FROM mestieri);
```

# Suggerimenti 3
1. Ti serve `DISTINCT`.
2. `CREATE VIEW mestieri AS SELECT DISTINCT classe FROM eroi;`

# Suggerimenti
1. Usa `AS` per rinominare.
2. `CREATE VIEW rubrica AS SELECT nome AS eroe, citta AS luogo FROM eroi;`

# Soluzione
```sql
CREATE VIEW rubrica AS
SELECT nome AS eroe, citta AS luogo FROM eroi;

CREATE VIEW tasse AS
SELECT nome, oro / 10 AS tassa FROM eroi;

CREATE VIEW mestieri AS
SELECT DISTINCT classe FROM eroi;
```
