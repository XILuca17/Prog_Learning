---
title: "Un pezzo di testo: SUBSTR"
type: code
xp: 25
---

# Spiegazione
`SUBSTR(testo, inizio, lunghezza)` prende un pezzo di testo. Le posizioni partono da **1**:

```sql
SELECT SUBSTR('Brando', 1, 3);   -- 'Bra'
SELECT SUBSTR('Brando', 4);      -- 'ndo' (fino alla fine)
```

# Esempio
```sql
SELECT nome, SUBSTR(nome, 1, 1) AS iniziale FROM eroi;
```

# Esercizio
Mostra `nome` e una colonna `sigla` con le **prime 3 lettere** della classe in **maiuscolo** (per esempio `GUE`).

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
-- scrivi qui la tua query

```

# Test
```sql
-- le colonne sono: nome, sigla
SELECT group_concat(name, ', ') = 'nome, sigla' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, UPPER(SUBSTR(classe, 1, 3)) AS sigla FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, UPPER(SUBSTR(classe, 1, 3)) AS sigla FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome, UPPER(SUBSTR(classe, 1, 3)) AS sigla FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Le funzioni si possono annidare: una dentro l'altra.
2. `UPPER(SUBSTR(classe, 1, 3)) AS sigla`

# Soluzione
```sql
SELECT nome, UPPER(SUBSTR(classe, 1, 3)) AS sigla FROM eroi;
```
