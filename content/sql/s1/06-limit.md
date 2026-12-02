---
title: "Poche righe con LIMIT"
type: code
xp: 25
---

# Spiegazione
`LIMIT n` alla fine della query mostra **al massimo n righe**. È utile per dare un'occhiata a una tabella grande:

```sql
SELECT nome FROM eroi LIMIT 2;
```

Senza un ordinamento (lo vedrai presto) le righe arrivano nell'ordine in cui sono salvate.

# Esempio
```sql
SELECT * FROM eroi LIMIT 1;
```

# Esercizio
Mostra `nome` e `classe` dei **primi 3** eroi della tabella.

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
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, classe FROM eroi LIMIT 3));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, classe FROM eroi LIMIT 3)) AND NOT EXISTS (SELECT * FROM (SELECT nome, classe FROM eroi LIMIT 3) EXCEPT SELECT * FROM risultato);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(classe) AS k FROM risultato)) = (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(classe) AS k FROM (SELECT nome, classe FROM eroi LIMIT 3)));
```

# Suggerimenti
1. `LIMIT` va alla fine, dopo `FROM eroi`.
2. `SELECT nome, classe FROM eroi LIMIT 3;`

# Soluzione
```sql
SELECT nome, classe FROM eroi LIMIT 3;
```
