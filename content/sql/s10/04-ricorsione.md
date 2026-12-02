---
title: "Query ricorsive"
type: code
xp: 25
---

# Spiegazione
Un `WITH RECURSIVE` può richiamare **sé stesso**: serve per gerarchie (chi è capo di chi) o per generare sequenze.

```sql
WITH RECURSIVE conta(n) AS (
  SELECT 1               -- punto di partenza
  UNION ALL
  SELECT n + 1 FROM conta WHERE n < 5   -- passo successivo
)
SELECT n FROM conta;     -- 1, 2, 3, 4, 5
```

# Esempio
```sql
WITH RECURSIVE pari(n) AS (SELECT 0 UNION ALL SELECT n + 2 FROM pari WHERE n < 10) SELECT n FROM pari;
```

# Esercizio
Trova **tutti i sottoposti** (diretti e indiretti) di **Nina** (id 3): mostra il loro `nome`.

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
-- scrivi qui la tua query

```

# Test
```sql
-- le colonne sono: nome
SELECT group_concat(name, ', ') = 'nome' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (WITH RECURSIVE sotto(id, nome) AS (SELECT id, nome FROM dipendenti WHERE capo_id = 3 UNION ALL SELECT d.id, d.nome FROM dipendenti AS d JOIN sotto AS s ON d.capo_id = s.id) SELECT nome FROM sotto));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (WITH RECURSIVE sotto(id, nome) AS (SELECT id, nome FROM dipendenti WHERE capo_id = 3 UNION ALL SELECT d.id, d.nome FROM dipendenti AS d JOIN sotto AS s ON d.capo_id = s.id) SELECT nome FROM sotto)) AND NOT EXISTS (SELECT * FROM (WITH RECURSIVE sotto(id, nome) AS (SELECT id, nome FROM dipendenti WHERE capo_id = 3 UNION ALL SELECT d.id, d.nome FROM dipendenti AS d JOIN sotto AS s ON d.capo_id = s.id) SELECT nome FROM sotto) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Punto di partenza: chi ha `capo_id = 3`. Passo: chi ha come capo qualcuno già trovato.
2. `… UNION ALL SELECT d.id, d.nome FROM dipendenti AS d JOIN sotto AS s ON d.capo_id = s.id`

# Soluzione
```sql
WITH RECURSIVE sotto(id, nome) AS (SELECT id, nome FROM dipendenti WHERE capo_id = 3 UNION ALL SELECT d.id, d.nome FROM dipendenti AS d JOIN sotto AS s ON d.capo_id = s.id) SELECT nome FROM sotto;
```
