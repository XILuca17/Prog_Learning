---
title: "Una query dentro l'altra"
type: code
xp: 25
---

# Spiegazione
Una **sottoquery** è una `SELECT` tra parentesi dentro un'altra query. Se restituisce **un solo valore** la puoi usare come un numero:

```sql
SELECT nome FROM eroi
WHERE livello > (SELECT AVG(livello) FROM eroi);
```

Prima si calcola la media, poi si confronta ogni eroe con quel valore.

# Esempio
```sql
SELECT nome FROM eroi WHERE oro = (SELECT MAX(oro) FROM eroi);
```

# Esercizio
Mostra `nome` e `oro` degli eroi con oro **superiore alla media**.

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
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, oro FROM eroi WHERE oro > (SELECT AVG(oro) FROM eroi)));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, oro FROM eroi WHERE oro > (SELECT AVG(oro) FROM eroi))) AND NOT EXISTS (SELECT * FROM (SELECT nome, oro FROM eroi WHERE oro > (SELECT AVG(oro) FROM eroi)) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. La sottoquery è `(SELECT AVG(oro) FROM eroi)`.
2. `WHERE oro > (SELECT AVG(oro) FROM eroi)`

# Soluzione
```sql
SELECT nome, oro FROM eroi WHERE oro > (SELECT AVG(oro) FROM eroi);
```
