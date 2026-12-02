---
title: "Rinominare con AS"
type: code
xp: 25
---

# Spiegazione
Con `AS` dai un **nome nuovo** (alias) a una colonna del risultato. La tabella non cambia: cambia solo l'intestazione di quello che vedi.

```sql
SELECT nome AS eroe FROM eroi;
```

La colonna si chiamerà `eroe` invece di `nome`.

# Esempio
```sql
SELECT nome AS personaggio, citta AS luogo FROM eroi;
```

# Esercizio
Mostra il nome degli eroi in una colonna chiamata `eroe` e la loro classe in una colonna chiamata `mestiere`.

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
-- le colonne sono: eroe, mestiere
SELECT group_concat(name, ', ') = 'eroe, mestiere' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome AS eroe, classe AS mestiere FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome AS eroe, classe AS mestiere FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome AS eroe, classe AS mestiere FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Dopo ogni colonna scrivi `AS` e il nuovo nome.
2. `SELECT nome AS eroe, classe AS mestiere FROM eroi;`

# Soluzione
```sql
SELECT nome AS eroe, classe AS mestiere FROM eroi;
```
