---
title: "Cambiare dati: UPDATE"
type: code
xp: 25
---

# Spiegazione
`UPDATE` modifica le righe esistenti:

```sql
UPDATE eroi SET citta = 'Roma' WHERE nome = 'Elsa';
```

⚠️ Il `WHERE` è fondamentale: **senza**, la modifica vale per **tutte** le righe!

# Esempio
```sql
UPDATE eroi SET classe = 'arcimaga' WHERE nome = 'Ada';
```

# Esercizio
Ivo si trasferisce a `Genova`: aggiorna solo la sua città.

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
-- Ivo vive a Genova
SELECT citta = 'Genova' FROM eroi WHERE nome = 'Ivo';
-- gli altri non sono cambiati
SELECT COUNT(*) = 1 FROM eroi WHERE citta = 'Genova';
```

# Suggerimenti
1. `SET colonna = valore` e poi `WHERE` per scegliere la riga.
2. `UPDATE eroi SET citta = 'Genova' WHERE nome = 'Ivo';`

# Soluzione
```sql
UPDATE eroi SET citta = 'Genova' WHERE nome = 'Ivo';
```
