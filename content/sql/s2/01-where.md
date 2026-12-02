---
title: "WHERE: tenere solo alcune righe"
type: code
xp: 25
---

# Spiegazione
`WHERE` filtra le righe: restano solo quelle per cui la **condizione** è vera.

```sql
SELECT nome FROM eroi WHERE classe = 'maga';
```

- il testo va **tra apici singoli**: `'maga'`
- i numeri si scrivono senza apici: `WHERE livello = 12`
- l'ordine è sempre: `SELECT … FROM … WHERE …`

# Esempio
```sql
SELECT nome, livello FROM eroi WHERE citta = 'Milano';
```

# Esercizio
Mostra `nome` e `oro` dei soli eroi di classe `guerriero`.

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
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, oro FROM eroi WHERE classe = 'guerriero'));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, oro FROM eroi WHERE classe = 'guerriero')) AND NOT EXISTS (SELECT * FROM (SELECT nome, oro FROM eroi WHERE classe = 'guerriero') EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. La condizione è `classe = 'guerriero'` (con gli apici).
2. `SELECT nome, oro FROM eroi WHERE classe = 'guerriero';`

# Soluzione
```sql
SELECT nome, oro FROM eroi WHERE classe = 'guerriero';
```
