---
title: "Sostituire i NULL: COALESCE"
type: code
xp: 25
---

# Spiegazione
`COALESCE(a, b)` restituisce `a`, ma se `a` è `NULL` restituisce `b`. Serve per mostrare un valore "di riserva":

```sql
SELECT nome, COALESCE(citta, 'sconosciuta') AS citta FROM eroi;
```

# Esempio
```sql
SELECT nome, COALESCE(citta, '?') AS dove FROM eroi;
```

# Esercizio
Mostra `nome` e una colonna `casa` con la città dell'eroe, o la parola `nomade` se la città manca.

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
-- le colonne sono: nome, casa
SELECT group_concat(name, ', ') = 'nome, casa' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, COALESCE(citta, 'nomade') AS casa FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, COALESCE(citta, 'nomade') AS casa FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome, COALESCE(citta, 'nomade') AS casa FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. `COALESCE(citta, 'nomade')`
2. Non dimenticare `AS casa`.

# Soluzione
```sql
SELECT nome, COALESCE(citta, 'nomade') AS casa FROM eroi;
```
