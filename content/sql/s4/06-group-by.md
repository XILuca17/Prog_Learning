---
title: "Un riassunto per gruppo: GROUP BY"
type: code
xp: 25
---

# Spiegazione
`GROUP BY colonna` divide le righe in **gruppi** con lo stesso valore, e le funzioni di aggregazione lavorano **su ogni gruppo**:

```sql
SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe;
```

Risultato: una riga per ogni classe, con quanti eroi ha. Nel `SELECT` metti la colonna del gruppo e le funzioni di aggregazione.

# Esempio
```sql
SELECT citta, COUNT(*) AS abitanti FROM eroi GROUP BY citta;
```

# Esercizio
Per ogni `classe`, mostra la **somma dell'oro** in una colonna `oro_totale`.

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
-- le colonne sono: classe, oro_totale
SELECT group_concat(name, ', ') = 'classe, oro_totale' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe)) AND NOT EXISTS (SELECT * FROM (SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Il gruppo è la classe: `GROUP BY classe`.
2. `SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe;`

# Soluzione
```sql
SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe;
```
