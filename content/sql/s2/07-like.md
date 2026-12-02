---
title: "Cercare nel testo: LIKE"
type: code
xp: 25
---

# Spiegazione
`LIKE` confronta un testo con un **modello**:
- `%` = qualsiasi sequenza di caratteri (anche nessuno)
- `_` = esattamente un carattere

```sql
WHERE nome LIKE 'A%'     -- inizia con A
WHERE nome LIKE '%o'     -- finisce con o
WHERE nome LIKE '%ri%'   -- contiene "ri"
```

In SQLite `LIKE` non distingue maiuscole e minuscole.

# Esempio
```sql
SELECT nome FROM eroi WHERE nome LIKE '%a';
```

# Esercizio
Mostra il `nome` degli eroi il cui nome **finisce con la lettera o**.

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
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome FROM eroi WHERE nome LIKE '%o'));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome FROM eroi WHERE nome LIKE '%o')) AND NOT EXISTS (SELECT * FROM (SELECT nome FROM eroi WHERE nome LIKE '%o') EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. "Finisce con o" → qualsiasi cosa prima, poi `o`.
2. `WHERE nome LIKE '%o'`

# Soluzione
```sql
SELECT nome FROM eroi WHERE nome LIKE '%o';
```
