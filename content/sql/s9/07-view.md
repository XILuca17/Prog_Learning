---
title: "Salvare una query: VIEW"
type: code
xp: 25
---

# Spiegazione
Una **vista** è una query salvata con un nome: si usa come una tabella, ma i dati vengono sempre letti dalle tabelle vere.

```sql
CREATE VIEW maghe AS
SELECT nome, livello FROM eroi WHERE classe = 'maga';

SELECT * FROM maghe;
```

# Esempio
```sql
CREATE VIEW poveri AS SELECT nome FROM eroi WHERE oro < 100;
```

# Esercizio
Crea la vista `romani` con `nome` e `oro` degli eroi di Roma, poi leggila con `SELECT * FROM romani;`.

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
-- la vista romani esiste
SELECT COUNT(*) = 1 FROM sqlite_master WHERE type = 'view' AND name = 'romani';
-- contiene Ada e Cleo
SELECT group_concat(nome, ',') = 'Ada,Cleo' FROM (SELECT nome FROM romani ORDER BY nome);
-- colonne nome, oro
SELECT group_concat(name, ',') = 'nome,oro' FROM (SELECT name FROM pragma_table_info('romani') ORDER BY cid);
```

# Suggerimenti
1. `CREATE VIEW romani AS SELECT nome, oro FROM eroi WHERE citta = 'Roma';`
2. Poi `SELECT * FROM romani;`

# Soluzione
```sql
CREATE VIEW romani AS SELECT nome, oro FROM eroi WHERE citta = 'Roma';
SELECT * FROM romani;
```
