---
title: "Pari merito: RANK e DENSE_RANK"
type: predict
xp: 20
---

# Spiegazione
Con i pari merito `ROW_NUMBER` dà comunque numeri diversi. Invece:
- `RANK()` → stesso numero ai pari merito, poi **salta** (1, 1, 3…)
- `DENSE_RANK()` → stesso numero, **senza** salti (1, 1, 2…)

# Esempio
```sql
SELECT nome, RANK() OVER (ORDER BY punti DESC) AS r FROM punteggi;
```

# Esercizio
Prevedi la tabella restituita dalla query e compilala nell'editor (nomi delle colonne nella prima riga, poi i valori).

# Dati
```sql
CREATE TABLE punteggi (nome TEXT, punti INTEGER);
INSERT INTO punteggi VALUES ('Ada', 90), ('Bob', 70), ('Cid', 90), ('Dea', 50);
```

# Codice
```sql
SELECT nome, punti,
  RANK() OVER (ORDER BY punti DESC) AS r,
  DENSE_RANK() OVER (ORDER BY punti DESC) AS d
FROM punteggi
ORDER BY punti DESC, nome;
```

# Suggerimenti
1. Ada e Cid hanno 90: entrambi r = 1 e d = 1.
2. `RANK` poi salta a 3; `DENSE_RANK` passa a 2.

# Soluzione
```
+------+-------+---+---+
| nome | punti | r | d |
+------+-------+---+---+
| Ada  | 90    | 1 | 1 |
| Cid  | 90    | 1 | 1 |
| Bob  | 70    | 3 | 2 |
| Dea  | 50    | 4 | 3 |
+------+-------+---+---+
(4 righe)
```
