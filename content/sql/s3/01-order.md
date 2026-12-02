---
title: "Ordinare con ORDER BY"
type: code
xp: 25
---

# Spiegazione
`ORDER BY colonna` ordina il risultato **dal più piccolo al più grande** (o in ordine alfabetico per il testo):

```sql
SELECT nome, livello FROM eroi ORDER BY livello;
```

`ORDER BY` va dopo `WHERE` (se c'è).

# Esempio
```sql
SELECT nome FROM eroi ORDER BY nome;
```

# Esercizio
Mostra `nome` e `oro` di tutti gli eroi, dal **meno** ricco al **più** ricco.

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
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, oro FROM eroi ORDER BY oro));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, oro FROM eroi ORDER BY oro)) AND NOT EXISTS (SELECT * FROM (SELECT nome, oro FROM eroi ORDER BY oro) EXCEPT SELECT * FROM risultato);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(oro) AS k FROM risultato)) = (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(oro) AS k FROM (SELECT nome, oro FROM eroi ORDER BY oro)));
```

# Suggerimenti
1. Dal più piccolo al più grande è l'ordine normale.
2. `ORDER BY oro`

# Soluzione
```sql
SELECT nome, oro FROM eroi ORDER BY oro;
```
