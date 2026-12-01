---
title: Funzioni finestra
type: predict
xp: 35
---

# Spiegazione
Le **funzioni finestra** calcolano valori su gruppi di righe **senza** raggrupparle: ogni riga resta al suo posto e riceve un valore calcolato sulla sua "finestra".

```sql
SELECT nome, classe, punti,
  RANK() OVER (ORDER BY punti DESC) AS posizione,
  RANK() OVER (PARTITION BY classe ORDER BY punti DESC) AS posizione_in_classe,
  SUM(punti) OVER (ORDER BY data) AS cumulativo
FROM risultati;
```

- `OVER (...)` definisce la finestra; `PARTITION BY` la divide in gruppi; `ORDER BY` ne stabilisce l'ordine
- `ROW_NUMBER()` numera 1, 2, 3…; `RANK()` dà lo stesso numero ai pari merito e poi salta; `DENSE_RANK()` non salta
- `LAG(col)` / `LEAD(col)` leggono la riga precedente / successiva

# Esempio
```sql
SELECT giorno, incasso, incasso - LAG(incasso) OVER (ORDER BY giorno) AS differenza FROM cassa;
```

# Esercizio
Prevedi la tabella restituita dalla query e compilala nell'editor qui sotto (nomi delle colonne nella prima riga, poi i valori).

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
1. Ada e Cid sono pari merito: entrambi hanno r = 1 e d = 1.
2. `RANK` poi salta al 3 (due persone prima); `DENSE_RANK` passa al 2.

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
