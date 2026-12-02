---
title: "Boss: il Re Spettro dei dati"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss conosce ogni trucco. Crea tre viste (`CREATE VIEW nome AS …;`) con funzioni finestra e ricorsione.

# Esempio
```sql
CREATE VIEW esempio AS
SELECT nome FROM eroi;
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Leggi l'obiettivo della fase attuale nella lista qui sotto.

# Dati
```sql
CREATE TABLE dipendenti (id INTEGER PRIMARY KEY, nome TEXT, ruolo TEXT, capo_id INTEGER, reparto TEXT, stipendio INTEGER);
INSERT INTO dipendenti VALUES
  (1, 'Regina', 'direttrice', NULL, 'direzione', 5000),
  (2, 'Marco', 'responsabile', 1, 'forgia', 3200),
  (3, 'Nina', 'responsabile', 1, 'magia', 3400),
  (4, 'Olaf', 'fabbro', 2, 'forgia', 2100),
  (5, 'Pia', 'fabbra', 2, 'forgia', 2300),
  (6, 'Quin', 'mago', 3, 'magia', 2600),
  (7, 'Rita', 'maga', 3, 'magia', 2600),
  (8, 'Sam', 'apprendista', 6, 'magia', 1500);
```

# Codice
```sql
-- crea qui le tue viste
```

# Fase 1
Vista `classifica_reparti`: `reparto`, `nome`, `stipendio` e `pos` (posizione per stipendio decrescente **dentro il reparto**, con `RANK`).

# Test 1
```sql
-- le colonne sono: reparto, nome, stipendio, pos
SELECT group_concat(name, ', ') = 'reparto, nome, stipendio, pos' FROM (SELECT name FROM pragma_table_info('classifica_reparti') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM classifica_reparti) = (SELECT COUNT(*) FROM (SELECT reparto, nome, stipendio, RANK() OVER (PARTITION BY reparto ORDER BY stipendio DESC) AS pos FROM dipendenti));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM classifica_reparti EXCEPT SELECT * FROM (SELECT reparto, nome, stipendio, RANK() OVER (PARTITION BY reparto ORDER BY stipendio DESC) AS pos FROM dipendenti)) AND NOT EXISTS (SELECT * FROM (SELECT reparto, nome, stipendio, RANK() OVER (PARTITION BY reparto ORDER BY stipendio DESC) AS pos FROM dipendenti) EXCEPT SELECT * FROM classifica_reparti);
```

# Suggerimenti 1
1. `RANK() OVER (PARTITION BY reparto ORDER BY stipendio DESC) AS pos`
2. Nessun `WHERE`: tutti i dipendenti.

# Fase 2
Vista `sopra_media_reparto`: `nome` e `reparto` di chi guadagna **più della media del proprio reparto** (usa `AVG(stipendio) OVER (PARTITION BY reparto)`).

# Test 2
```sql
-- le colonne sono: nome, reparto
SELECT group_concat(name, ', ') = 'nome, reparto' FROM (SELECT name FROM pragma_table_info('sopra_media_reparto') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM sopra_media_reparto) = (SELECT COUNT(*) FROM (SELECT nome, reparto FROM (SELECT nome, reparto, stipendio, AVG(stipendio) OVER (PARTITION BY reparto) AS media FROM dipendenti) AS t WHERE stipendio > media));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM sopra_media_reparto EXCEPT SELECT * FROM (SELECT nome, reparto FROM (SELECT nome, reparto, stipendio, AVG(stipendio) OVER (PARTITION BY reparto) AS media FROM dipendenti) AS t WHERE stipendio > media)) AND NOT EXISTS (SELECT * FROM (SELECT nome, reparto FROM (SELECT nome, reparto, stipendio, AVG(stipendio) OVER (PARTITION BY reparto) AS media FROM dipendenti) AS t WHERE stipendio > media) EXCEPT SELECT * FROM sopra_media_reparto);
```

# Suggerimenti 2
1. Calcola la media del reparto in una sottoquery o in un `WITH`.
2. Poi `WHERE stipendio > media`.

# Fase 3
Vista `catena`: con `WITH RECURSIVE`, la catena dei capi di **Sam** (id 8) fino in cima: `nome` e `livello` (0 per Sam, 1 per il suo capo, …).

# Test 3
```sql
-- le colonne sono: nome, livello
SELECT group_concat(name, ', ') = 'nome, livello' FROM (SELECT name FROM pragma_table_info('catena') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM catena) = (SELECT COUNT(*) FROM (WITH RECURSIVE su(id, nome, capo_id, livello) AS (SELECT id, nome, capo_id, 0 FROM dipendenti WHERE id = 8 UNION ALL SELECT d.id, d.nome, d.capo_id, s.livello + 1 FROM dipendenti AS d JOIN su AS s ON d.id = s.capo_id) SELECT nome, livello FROM su));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM catena EXCEPT SELECT * FROM (WITH RECURSIVE su(id, nome, capo_id, livello) AS (SELECT id, nome, capo_id, 0 FROM dipendenti WHERE id = 8 UNION ALL SELECT d.id, d.nome, d.capo_id, s.livello + 1 FROM dipendenti AS d JOIN su AS s ON d.id = s.capo_id) SELECT nome, livello FROM su)) AND NOT EXISTS (SELECT * FROM (WITH RECURSIVE su(id, nome, capo_id, livello) AS (SELECT id, nome, capo_id, 0 FROM dipendenti WHERE id = 8 UNION ALL SELECT d.id, d.nome, d.capo_id, s.livello + 1 FROM dipendenti AS d JOIN su AS s ON d.id = s.capo_id) SELECT nome, livello FROM su) EXCEPT SELECT * FROM catena);
```

# Suggerimenti 3
1. Parti da Sam con livello 0; il passo trova il capo: `d.id = s.capo_id`.
2. `SELECT d.id, d.nome, d.capo_id, s.livello + 1 FROM dipendenti AS d JOIN su AS s ON d.id = s.capo_id`

# Suggerimenti
1. `RANK() OVER (PARTITION BY reparto ORDER BY stipendio DESC) AS pos`
2. Nessun `WHERE`: tutti i dipendenti.

# Soluzione
```sql
CREATE VIEW classifica_reparti AS
SELECT reparto, nome, stipendio, RANK() OVER (PARTITION BY reparto ORDER BY stipendio DESC) AS pos FROM dipendenti;

CREATE VIEW sopra_media_reparto AS
SELECT nome, reparto FROM (SELECT nome, reparto, stipendio, AVG(stipendio) OVER (PARTITION BY reparto) AS media FROM dipendenti) AS t WHERE stipendio > media;

CREATE VIEW catena AS
WITH RECURSIVE su(id, nome, capo_id, livello) AS (SELECT id, nome, capo_id, 0 FROM dipendenti WHERE id = 8 UNION ALL SELECT d.id, d.nome, d.capo_id, s.livello + 1 FROM dipendenti AS d JOIN su AS s ON d.id = s.capo_id) SELECT nome, livello FROM su;
```
