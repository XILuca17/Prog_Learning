---
title: CTE ricorsive
type: fill
xp: 35
---

# Spiegazione
Una CTE **ricorsiva** fa riferimento a sé stessa: è il modo di SQL per percorrere **gerarchie** (organigrammi, cartelle, alberi genealogici) o generare sequenze.

```sql
WITH RECURSIVE numeri(n) AS (
  SELECT 1                         -- caso base
  UNION ALL
  SELECT n + 1 FROM numeri         -- passo ricorsivo
  WHERE n < 5                      -- condizione di arresto!
)
SELECT n FROM numeri;              -- 1, 2, 3, 4, 5
```

Per una gerarchia, il caso base prende la radice e il passo ricorsivo unisce i figli delle righe già trovate.

# Esempio
```sql
WITH RECURSIVE capi(id, nome, livello) AS (
  SELECT id, nome, 0 FROM dipendenti WHERE capo_id IS NULL
  UNION ALL
  SELECT d.id, d.nome, c.livello + 1 FROM dipendenti d JOIN capi c ON d.capo_id = c.id
)
SELECT * FROM capi;
```

# Esercizio
Completa la query che, partendo dalla cartella radice (`genitore` NULL), elenca tutte le cartelle con il loro **percorso** completo (es. `/giochi/retro`), in ordine di percorso.

# Dati
```sql
CREATE TABLE cartelle (id INTEGER PRIMARY KEY, nome TEXT, genitore INTEGER);
INSERT INTO cartelle VALUES (1, '', NULL), (2, 'giochi', 1), (3, 'retro', 2), (4, 'musica', 1), (5, 'chiptune', 4);
```

# Codice
```sql
WITH ___ albero(id, percorso) AS (
  SELECT id, '' FROM cartelle WHERE genitore IS ___
  UNION ___
  SELECT c.id, a.percorso || '/' || c.nome
  FROM cartelle AS c
  JOIN albero AS a ON c.genitore = a.___
)
SELECT percorso FROM albero WHERE percorso <> '' ORDER BY percorso;
```

# Test
```sql
-- quattro cartelle (radice esclusa)
SELECT COUNT(*) = 4 FROM risultato;
-- percorsi completi
SELECT group_concat(percorso, ',') = '/giochi,/giochi/retro,/musica,/musica/chiptune' FROM risultato;
```

# Suggerimenti
1. Una CTE che richiama sé stessa si dichiara con `WITH RECURSIVE`.
2. La radice ha il genitore `NULL`; caso base e passo si uniscono con `UNION ALL`.
3. Un figlio è collegato alla cartella già trovata tramite il suo `id`.

# Soluzione
```sql
WITH RECURSIVE albero(id, percorso) AS (
  SELECT id, '' FROM cartelle WHERE genitore IS NULL
  UNION ALL
  SELECT c.id, a.percorso || '/' || c.nome
  FROM cartelle AS c
  JOIN albero AS a ON c.genitore = a.id
)
SELECT percorso FROM albero WHERE percorso <> '' ORDER BY percorso;
```
