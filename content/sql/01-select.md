---
title: SELECT e FROM
type: code
xp: 20
---

# Spiegazione
Un database contiene **tabelle**, fatte di righe e colonne, come un foglio di calcolo.

Per leggere i dati si usa `SELECT`:

```sql
SELECT nome, livello FROM eroi;
```

- dopo `SELECT` scrivi le **colonne** che vuoi (separate da virgole), oppure `*` per tutte
- dopo `FROM` scrivi la **tabella**
- il punto e virgola chiude l'istruzione

Le parole chiave si scrivono di solito in MAIUSCOLO, ma SQL le capisce anche in minuscolo.

# Esempio
```sql
SELECT * FROM eroi;
```

# Esercizio
Scrivi una query che mostri **solo** le colonne `nome` e `classe` (in quest'ordine) di tutti gli eroi. Premi **Esegui** per vedere il risultato come tabella.

# Dati
```sql
CREATE TABLE eroi (id INTEGER PRIMARY KEY, nome TEXT, classe TEXT, livello INTEGER, oro INTEGER);
INSERT INTO eroi VALUES
  (1, 'Ada', 'maga', 12, 340),
  (2, 'Brando', 'guerriero', 8, 120),
  (3, 'Cleo', 'ladra', 15, 990),
  (4, 'Dario', 'guerriero', 3, 15),
  (5, 'Elsa', 'maga', 7, 210),
  (6, 'Fabio', 'chierico', 10, 75);
```

# Codice
```sql
-- scrivi qui la tua query

```

# Test
```sql
-- tutte le 6 righe
SELECT COUNT(*) = 6 FROM risultato;
-- esattamente 2 colonne: nome e classe
SELECT COUNT(*) = 2 AND SUM(name IN ('nome', 'classe')) = 2 FROM pragma_table_info('risultato');
-- la prima colonna è nome
SELECT name = 'nome' FROM pragma_table_info('risultato') WHERE cid = 0;
```

# Suggerimenti
1. La forma è `SELECT colonna1, colonna2 FROM tabella;`
2. La tabella si chiama `eroi`.

# Soluzione
```sql
SELECT nome, classe FROM eroi;
```
