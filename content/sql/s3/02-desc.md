---
title: "Ordine decrescente: DESC"
type: code
xp: 25
---

# Spiegazione
Aggiungendo `DESC` l'ordine si rovescia: **dal più grande al più piccolo** (o dalla Z alla A).

```sql
SELECT nome, livello FROM eroi ORDER BY livello DESC;
```

L'ordine normale si chiama `ASC` (si può omettere).

# Esempio
```sql
SELECT nome FROM eroi ORDER BY nome DESC;
```

# Esercizio
Mostra `nome` e `livello` degli eroi di **Roma**, dal livello **più alto** al più basso.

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
-- le colonne sono: nome, livello
SELECT group_concat(name, ', ') = 'nome, livello' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, livello FROM eroi WHERE citta = 'Roma' ORDER BY livello DESC));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, livello FROM eroi WHERE citta = 'Roma' ORDER BY livello DESC)) AND NOT EXISTS (SELECT * FROM (SELECT nome, livello FROM eroi WHERE citta = 'Roma' ORDER BY livello DESC) EXCEPT SELECT * FROM risultato);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(livello) AS k FROM risultato)) = (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(livello) AS k FROM (SELECT nome, livello FROM eroi WHERE citta = 'Roma' ORDER BY livello DESC)));
```

# Suggerimenti
1. Prima il filtro `WHERE`, poi `ORDER BY`.
2. `ORDER BY livello DESC`

# Soluzione
```sql
SELECT nome, livello FROM eroi WHERE citta = 'Roma' ORDER BY livello DESC;
```
