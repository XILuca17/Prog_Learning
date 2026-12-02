---
title: "Fare calcoli"
type: code
xp: 25
---

# Spiegazione
Nel `SELECT` puoi anche **calcolare** valori nuovi con `+ - * /`. Il calcolo viene fatto riga per riga:

```sql
SELECT nome, livello + 1 AS prossimo_livello FROM eroi;
```

Conviene sempre dare un nome al calcolo con `AS`.

# Esempio
```sql
SELECT nome, oro / 10 AS decimi FROM eroi;
```

# Esercizio
Il re raddoppia l'oro di tutti! Mostra `nome` e, in una colonna chiamata `oro_doppio`, l'oro moltiplicato per 2.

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
-- le colonne sono: nome, oro_doppio
SELECT group_concat(name, ', ') = 'nome, oro_doppio' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, oro * 2 AS oro_doppio FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, oro * 2 AS oro_doppio FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome, oro * 2 AS oro_doppio FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. La moltiplicazione si scrive con `*`: `oro * 2`.
2. `SELECT nome, oro * 2 AS oro_doppio FROM eroi;`

# Soluzione
```sql
SELECT nome, oro * 2 AS oro_doppio FROM eroi;
```
