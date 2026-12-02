---
title: "Cos'è una tabella"
type: code
xp: 25
---

# Spiegazione
Un **database** contiene delle **tabelle**. Una tabella è come un foglio di calcolo:
- ogni **colonna** ha un nome (`nome`, `classe`, `oro`…)
- ogni **riga** è un elemento (un eroe)

Per *leggere* una tabella si usa `SELECT`. L'asterisco `*` vuol dire "tutte le colonne":

```sql
SELECT * FROM eroi;
```

Si legge: "seleziona tutte le colonne dalla tabella eroi". Il punto e virgola chiude l'istruzione.

# Esempio
```sql
SELECT * FROM eroi;
```

# Esercizio
Mostra **tutta** la tabella `eroi` (tutte le righe e tutte le colonne). Premi **Esegui** per vedere il risultato.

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
-- le colonne sono: id, nome, classe, livello, oro, citta
SELECT group_concat(name, ', ') = 'id, nome, classe, livello, oro, citta' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT * FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT * FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT * FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Serve una sola istruzione: `SELECT` … `FROM` …
2. `*` significa "tutte le colonne": `SELECT * FROM eroi;`

# Soluzione
```sql
SELECT * FROM eroi;
```
