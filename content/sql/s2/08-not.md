---
title: "Il contrario: NOT"
type: code
xp: 25
---

# Spiegazione
`NOT` rovescia una condizione:

```sql
WHERE classe NOT IN ('maga', 'ladra')
WHERE nome NOT LIKE 'A%'
WHERE NOT (oro > 100)
```

# Esempio
```sql
SELECT nome FROM eroi WHERE nome NOT LIKE '%a';
```

# Esercizio
Mostra `nome` e `classe` degli eroi che **non** sono né guerrieri né maghe (usa `NOT IN`).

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
-- le colonne sono: nome, classe
SELECT group_concat(name, ', ') = 'nome, classe' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, classe FROM eroi WHERE classe NOT IN ('guerriero', 'maga')));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, classe FROM eroi WHERE classe NOT IN ('guerriero', 'maga'))) AND NOT EXISTS (SELECT * FROM (SELECT nome, classe FROM eroi WHERE classe NOT IN ('guerriero', 'maga')) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. `NOT IN` funziona come `IN`, ma tiene tutto il resto.
2. `WHERE classe NOT IN ('guerriero', 'maga')`

# Soluzione
```sql
SELECT nome, classe FROM eroi WHERE classe NOT IN ('guerriero', 'maga');
```
