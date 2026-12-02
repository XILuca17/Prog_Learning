---
title: "Aggiungere una riga: INSERT"
type: code
xp: 25
---

# Spiegazione
`INSERT INTO` aggiunge righe. Si elencano le colonne e poi i valori **nello stesso ordine**:

```sql
INSERT INTO eroi (nome, classe, livello, oro, citta)
VALUES ('Zoe', 'maga', 1, 0, 'Roma');
```

L'`id` (chiave primaria intera) se non lo indichi viene assegnato da solo.

# Esempio
```sql
INSERT INTO eroi (nome, classe, livello, oro) VALUES ('Leo', 'ladro', 2, 10);
```

# Esercizio
Aggiungi l'eroe `Luna`, classe `chierica`, livello `4`, oro `60`, città `Torino`.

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
-- ora gli eroi sono 9
SELECT COUNT(*) = 9 FROM eroi;
-- Luna c'è con i dati giusti
SELECT COUNT(*) = 1 FROM eroi WHERE nome = 'Luna' AND classe = 'chierica' AND livello = 4 AND oro = 60 AND citta = 'Torino';
```

# Suggerimenti
1. Colonne tra parentesi, poi `VALUES (…)` con i valori nello stesso ordine.
2. `INSERT INTO eroi (nome, classe, livello, oro, citta) VALUES ('Luna', 'chierica', 4, 60, 'Torino');`

# Soluzione
```sql
INSERT INTO eroi (nome, classe, livello, oro, citta) VALUES ('Luna', 'chierica', 4, 60, 'Torino');
```
