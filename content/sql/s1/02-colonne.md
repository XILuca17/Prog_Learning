---
title: "Scegliere le colonne"
type: code
xp: 25
---

# Spiegazione
Spesso non servono tutte le colonne. Al posto di `*` si scrive l'**elenco delle colonne**, separate da virgole:

```sql
SELECT nome, livello FROM eroi;
```

Le colonne compaiono nel risultato **nell'ordine in cui le scrivi**.

# Esempio
```sql
SELECT classe, nome FROM eroi;
```

# Esercizio
Mostra solo le colonne `nome` e `oro` (in quest'ordine) di tutti gli eroi.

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
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, oro FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, oro FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome, oro FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Scrivi i nomi delle colonne dopo `SELECT`, separati da una virgola.
2. `SELECT nome, oro FROM eroi;`

# Soluzione
```sql
SELECT nome, oro FROM eroi;
```
