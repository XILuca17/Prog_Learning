---
title: "Funzioni sul testo"
type: code
xp: 25
---

# Spiegazione
SQL ha funzioni per trasformare il testo:

| Funzione | Esempio | Risultato |
|---|---|---|
| `UPPER(t)` | `UPPER('ada')` | `ADA` |
| `LOWER(t)` | `LOWER('ADA')` | `ada` |
| `LENGTH(t)` | `LENGTH('Ada')` | `3` |

```sql
SELECT UPPER(nome) AS grido FROM eroi;
```

# Esempio
```sql
SELECT nome, LENGTH(nome) AS lettere FROM eroi;
```

# Esercizio
Mostra la classe in **maiuscolo** (colonna `classe`) e la **lunghezza** del nome (colonna `lettere`) di ogni eroe.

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
-- le colonne sono: classe, lettere
SELECT group_concat(name, ', ') = 'classe, lettere' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT UPPER(classe) AS classe, LENGTH(nome) AS lettere FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT UPPER(classe) AS classe, LENGTH(nome) AS lettere FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT UPPER(classe) AS classe, LENGTH(nome) AS lettere FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. `UPPER(classe)` e `LENGTH(nome)`.
2. Ricordati gli alias `AS classe` e `AS lettere`.

# Soluzione
```sql
SELECT UPPER(classe) AS classe, LENGTH(nome) AS lettere FROM eroi;
```
