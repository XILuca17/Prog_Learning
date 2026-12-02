---
title: "COUNT di una colonna"
type: predict
xp: 20
---

# Spiegazione
`COUNT(*)` conta **tutte** le righe. `COUNT(colonna)` conta solo le righe in cui quella colonna **non è NULL**.

```sql
SELECT COUNT(*) AS righe, COUNT(citta) AS con_citta FROM eroi;
```

E `COUNT(DISTINCT colonna)` conta i valori **diversi**.

# Esempio
```sql
SELECT COUNT(DISTINCT classe) AS classi FROM eroi;
```

# Esercizio
Guarda i dati e prevedi la tabella restituita dalla query. Compilala nell'editor (prima riga: nomi delle colonne).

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
SELECT COUNT(*) AS tutti, COUNT(citta) AS con_citta, COUNT(DISTINCT citta) AS citta_diverse FROM eroi;
```

# Suggerimenti
1. Gli eroi sono 8; due non hanno città.
2. Le città diverse sono Roma, Milano, Napoli, Torino.

# Soluzione
```
+-------+-----------+---------------+
| tutti | con_citta | citta_diverse |
+-------+-----------+---------------+
| 8     | 6         | 4             |
+-------+-----------+---------------+
(1 riga)
```
