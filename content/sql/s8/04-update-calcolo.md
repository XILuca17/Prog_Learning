---
title: "UPDATE con un calcolo"
type: code
xp: 25
---

# Spiegazione
Nel `SET` puoi usare il **valore attuale** della colonna:

```sql
UPDATE eroi SET livello = livello + 1 WHERE classe = 'maga';
```

Ogni maga sale di un livello. Puoi cambiare più colonne: `SET a = …, b = …`.

# Esempio
```sql
UPDATE eroi SET oro = oro - 10 WHERE oro > 100;
```

# Esercizio
Premio per i guerrieri: aumenta di **50** l'oro e di **1** il livello di **tutti i guerrieri**.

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
-- Brando ha 170 d'oro e livello 9
SELECT oro = 170 AND livello = 9 FROM eroi WHERE nome = 'Brando';
-- Ivo ha 350 d'oro e livello 13
SELECT oro = 350 AND livello = 13 FROM eroi WHERE nome = 'Ivo';
-- le maghe non cambiano
SELECT oro = 340 AND livello = 12 FROM eroi WHERE nome = 'Ada';
```

# Suggerimenti
1. Due assegnazioni nello stesso `SET`, separate da virgola.
2. `UPDATE eroi SET oro = oro + 50, livello = livello + 1 WHERE classe = 'guerriero';`

# Soluzione
```sql
UPDATE eroi SET oro = oro + 50, livello = livello + 1 WHERE classe = 'guerriero';
```
