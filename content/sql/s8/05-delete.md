---
title: "Cancellare righe: DELETE"
type: code
xp: 25
---

# Spiegazione
`DELETE FROM` cancella le righe che rispettano il `WHERE`:

```sql
DELETE FROM eroi WHERE oro = 0;
```

⚠️ Come per `UPDATE`: **senza `WHERE` cancella tutta la tabella**.

# Esempio
```sql
DELETE FROM eroi WHERE nome = 'Dario';
```

# Esercizio
Cancella gli eroi che hanno **meno di 100** d'oro.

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
-- restano 6 eroi
SELECT COUNT(*) = 6 FROM eroi;
-- nessuno con meno di 100
SELECT COUNT(*) = 0 FROM eroi WHERE oro < 100;
```

# Suggerimenti
1. Il filtro è `oro < 100`.
2. `DELETE FROM eroi WHERE oro < 100;`

# Soluzione
```sql
DELETE FROM eroi WHERE oro < 100;
```
