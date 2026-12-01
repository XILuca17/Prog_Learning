---
title: "Boss finale: l'analista del regno"
type: boss
xp: 200
---

# Spiegazione
L'ultimo boss del mondo SQL è il **Gran Ciambellano dei Dati**. Vuole un cruscotto completo delle vendite del regno: dovrai usare **CTE, funzioni finestra, CTE ricorsive e funzioni di data**. Come nel boss precedente, ogni fase ti chiede una **vista**.

# Esempio
```sql
CREATE VIEW v AS
WITH t AS (SELECT 1 AS x)
SELECT x FROM t;
```

# Esercizio
Le vendite del regno sono nella tabella `vendite`. Crea tre viste.

# Dati
```sql
CREATE TABLE vendite (id INTEGER PRIMARY KEY, data TEXT, regione TEXT, importo INTEGER);
INSERT INTO vendite (data, regione, importo) VALUES
  ('2026-01-05', 'Nord', 100), ('2026-01-20', 'Sud', 80), ('2026-02-03', 'Nord', 50),
  ('2026-02-14', 'Sud', 120), ('2026-02-28', 'Nord', 70), ('2026-04-10', 'Sud', 30);
```

# Codice
```sql
-- crea qui le tue viste

```

# Fase 1
Crea la vista `mensile` con `mese` (nel formato `AAAA-MM`, usa `STRFTIME('%Y-%m', data)`) e `totale` delle vendite di quel mese.

# Test 1
```sql
-- tre mesi con vendite
SELECT COUNT(*) = 3 FROM mensile;
-- totali giusti
SELECT group_concat(mese || ':' || totale, ',') = '2026-01:180,2026-02:240,2026-04:30' FROM (SELECT * FROM mensile ORDER BY mese);
```

# Fase 2
Crea la vista `classifica_regioni` con `regione`, `data`, `importo` e `posizione`: la posizione della vendita **dentro la sua regione** per importo decrescente (usa `ROW_NUMBER()` con `PARTITION BY`).

# Test 2
```sql
-- sei vendite
SELECT COUNT(*) = 6 FROM classifica_regioni;
-- la vendita migliore del Sud è quella da 120
SELECT importo = 120 FROM classifica_regioni WHERE regione = 'Sud' AND posizione = 1;
-- la terza del Nord è quella da 50
SELECT importo = 50 FROM classifica_regioni WHERE regione = 'Nord' AND posizione = 3;
```

# Fase 3
Crea la vista `calendario` con `mese` e `totale` per **tutti** i mesi da `2026-01` a `2026-04`, anche quelli senza vendite (totale 0). Genera i mesi con una CTE ricorsiva usando `DATE(m, '+1 month')`.

# Test 3
```sql
-- quattro mesi
SELECT COUNT(*) = 4 FROM calendario;
-- marzo a zero
SELECT totale = 0 FROM calendario WHERE mese = '2026-03';
-- elenco completo
SELECT group_concat(mese || ':' || totale, ',') = '2026-01:180,2026-02:240,2026-03:0,2026-04:30' FROM (SELECT * FROM calendario ORDER BY mese);
```

# Suggerimenti
1. Fase 1: `CREATE VIEW mensile AS SELECT STRFTIME('%Y-%m', data) AS mese, SUM(importo) AS totale FROM vendite GROUP BY mese;`
2. Fase 2: `ROW_NUMBER() OVER (PARTITION BY regione ORDER BY importo DESC) AS posizione`.
3. Fase 3: `WITH RECURSIVE mesi(m) AS (SELECT '2026-01-01' UNION ALL SELECT DATE(m, '+1 month') FROM mesi WHERE m < '2026-04-01')`, poi `LEFT JOIN mensile` sul mese (`STRFTIME('%Y-%m', m)`) e `COALESCE(totale, 0)`.

# Soluzione
```sql
CREATE VIEW mensile AS
SELECT STRFTIME('%Y-%m', data) AS mese, SUM(importo) AS totale
FROM vendite
GROUP BY mese;

CREATE VIEW classifica_regioni AS
SELECT regione, data, importo,
  ROW_NUMBER() OVER (PARTITION BY regione ORDER BY importo DESC) AS posizione
FROM vendite;

CREATE VIEW calendario AS
WITH RECURSIVE mesi(m) AS (
  SELECT '2026-01-01'
  UNION ALL
  SELECT DATE(m, '+1 month') FROM mesi WHERE m < '2026-04-01'
)
SELECT STRFTIME('%Y-%m', m) AS mese, COALESCE(x.totale, 0) AS totale
FROM mesi
LEFT JOIN mensile AS x ON x.mese = STRFTIME('%Y-%m', m);
```
