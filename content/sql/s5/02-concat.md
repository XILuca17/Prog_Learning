---
title: "Unire testi con ||"
type: code
xp: 25
---

# Spiegazione
L'operatore `||` **unisce** (concatena) due testi:

```sql
SELECT nome || ' di ' || citta AS titolo FROM eroi;
```

→ `Ada di Roma`. Se uno dei due pezzi è `NULL`, il risultato è `NULL`.

# Esempio
```sql
SELECT nome || '!' AS saluto FROM eroi;
```

# Esercizio
Mostra una colonna `scheda` come `Ada (maga)`: il nome, uno spazio e la classe tra parentesi.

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
-- le colonne sono: scheda
SELECT group_concat(name, ', ') = 'scheda' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome || ' (' || classe || ')' AS scheda FROM eroi));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome || ' (' || classe || ')' AS scheda FROM eroi)) AND NOT EXISTS (SELECT * FROM (SELECT nome || ' (' || classe || ')' AS scheda FROM eroi) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. I pezzi sono: nome, ' (', classe, ')'.
2. `nome || ' (' || classe || ')' AS scheda`

# Soluzione
```sql
SELECT nome || ' (' || classe || ')' AS scheda FROM eroi;
```
