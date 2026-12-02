---
title: "Togliere i doppioni con DISTINCT"
type: code
xp: 25
---

# Spiegazione
Se una colonna contiene valori ripetuti, `DISTINCT` li mostra **una volta sola**:

```sql
SELECT DISTINCT citta FROM eroi;
```

Ci sono tre eroi guerrieri, ma `SELECT DISTINCT classe` mostra `guerriero` una volta.

# Esempio
```sql
SELECT DISTINCT citta FROM eroi;
```

# Esercizio
Mostra l'elenco delle **classi** degli eroi, senza ripetizioni (una sola colonna `classe`).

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
-- le colonne sono: classe
SELECT group_concat(name, ', ') = 'classe' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT DISTINCT classe FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT DISTINCT classe FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT DISTINCT classe FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. `DISTINCT` va subito dopo `SELECT`.
2. `SELECT DISTINCT classe FROM eroi;`

# Soluzione
```sql
SELECT DISTINCT classe FROM eroi;
```
