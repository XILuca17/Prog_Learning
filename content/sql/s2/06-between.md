---
title: "Un intervallo: BETWEEN"
type: code
xp: 25
---

# Spiegazione
`BETWEEN a AND b` tiene i valori **da a fino a b, estremi compresi**:

```sql
SELECT nome FROM eroi WHERE livello BETWEEN 5 AND 10;
```

è come `livello >= 5 AND livello <= 10`.

# Esempio
```sql
SELECT nome FROM eroi WHERE oro BETWEEN 100 AND 300;
```

# Esercizio
Mostra `nome` e `oro` degli eroi con oro **tra 200 e 450** (compresi), usando `BETWEEN`.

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
-- le colonne sono: nome, oro
SELECT group_concat(name, ', ') = 'nome, oro' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, oro FROM eroi WHERE oro BETWEEN 200 AND 450));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, oro FROM eroi WHERE oro BETWEEN 200 AND 450)) AND NOT EXISTS (SELECT * FROM (SELECT nome, oro FROM eroi WHERE oro BETWEEN 200 AND 450) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. La forma è `colonna BETWEEN minimo AND massimo`.
2. `WHERE oro BETWEEN 200 AND 450`

# Soluzione
```sql
SELECT nome, oro FROM eroi WHERE oro BETWEEN 200 AND 450;
```
