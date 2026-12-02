---
title: "Il valore mancante: NULL"
type: code
xp: 25
---

# Spiegazione
Quando un dato **manca** la cella contiene `NULL` ("niente"). Elsa e Ivo non hanno una città.

Attenzione: `NULL` non si confronta con `=`! Si usa:

```sql
WHERE citta IS NULL       -- manca
WHERE citta IS NOT NULL   -- c'è
```

`citta = NULL` non è mai vero: restituisce zero righe.

# Esempio
```sql
SELECT nome FROM eroi WHERE citta IS NOT NULL;
```

# Esercizio
Mostra il `nome` degli eroi **senza città**.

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
-- le colonne sono: nome
SELECT group_concat(name, ', ') = 'nome' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome FROM eroi WHERE citta IS NULL));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome FROM eroi WHERE citta IS NULL)) AND NOT EXISTS (SELECT * FROM (SELECT nome FROM eroi WHERE citta IS NULL) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Non usare `=` con NULL.
2. `WHERE citta IS NULL`

# Soluzione
```sql
SELECT nome FROM eroi WHERE citta IS NULL;
```
