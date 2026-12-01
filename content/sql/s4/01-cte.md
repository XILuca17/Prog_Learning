---
title: WITH (CTE)
type: code
xp: 30
---

# Spiegazione
Una **CTE** (*Common Table Expression*) dà un nome a una query temporanea, da usare nella query principale. Rende leggibili le query complicate, come delle "variabili" di SQL:

```sql
WITH totali AS (
  SELECT cliente_id, SUM(importo) AS speso
  FROM ordini
  GROUP BY cliente_id
)
SELECT c.nome, t.speso
FROM clienti c JOIN totali t ON t.cliente_id = c.id
WHERE t.speso > 100;
```

Si possono definire più CTE separate da virgole, e ognuna può usare le precedenti.

# Esempio
```sql
WITH cari AS (SELECT * FROM giochi WHERE prezzo > 25)
SELECT genere, COUNT(*) FROM cari GROUP BY genere;
```

# Esercizio
Usando una CTE chiamata `per_giocatore` (somma dei punti di ogni giocatore), mostra `nome` e `totale` dei giocatori che hanno totalizzato **più della media** dei totali, ordinati per totale decrescente.

# Dati
```sql
CREATE TABLE partite (giocatore TEXT, punti INTEGER);
INSERT INTO partite VALUES ('Ada', 10), ('Ada', 30), ('Bob', 5), ('Cid', 20), ('Cid', 25), ('Dea', 8), ('Dea', 2);
```

# Codice
```sql
-- scrivi qui

```

# Test
```sql
-- due giocatori sopra la media (media dei totali = 25)
SELECT COUNT(*) = 2 FROM risultato;
-- Cid e Ada
SELECT group_concat(nome || ':' || totale, ',') = 'Cid:45,Ada:40' FROM risultato;
```

# Suggerimenti
1. `WITH per_giocatore AS (SELECT giocatore AS nome, SUM(punti) AS totale FROM partite GROUP BY giocatore)`
2. Poi `SELECT nome, totale FROM per_giocatore WHERE totale > (SELECT AVG(totale) FROM per_giocatore)`.
3. Non dimenticare `ORDER BY totale DESC`.

# Soluzione
```sql
WITH per_giocatore AS (
  SELECT giocatore AS nome, SUM(punti) AS totale
  FROM partite
  GROUP BY giocatore
)
SELECT nome, totale
FROM per_giocatore
WHERE totale > (SELECT AVG(totale) FROM per_giocatore)
ORDER BY totale DESC;
```
