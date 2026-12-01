---
title: LEFT JOIN
type: predict
xp: 30
---

# Spiegazione
Il normale `JOIN` (detto `INNER JOIN`) tiene solo le righe che hanno una corrispondenza in **entrambe** le tabelle.

Il `LEFT JOIN` tiene **tutte** le righe della tabella di sinistra; dove non c'è corrispondenza, le colonne di destra valgono `NULL`.

```sql
SELECT g.nome, p.punti
FROM giocatori AS g
LEFT JOIN punteggi AS p ON p.giocatore_id = g.id;
```

È perfetto per trovare chi **non** ha qualcosa: `... LEFT JOIN ... WHERE p.id IS NULL`.

# Esempio
```sql
SELECT c.nome FROM clienti c LEFT JOIN ordini o ON o.cliente_id = c.id WHERE o.id IS NULL;
-- clienti che non hanno mai ordinato
```

# Esercizio
Guarda i dati e prevedi la tabella restituita dalla query. Compilala nell'editor qui sotto: nella prima riga i **nomi delle colonne** (con `AS` la colonna prende il nome dell'alias), poi una riga per ogni risultato. Puoi aggiungere o togliere righe e colonne; maiuscole e spazi non contano. I valori NULL si possono lasciare vuoti.

# Dati
```sql
CREATE TABLE giocatori (id INTEGER PRIMARY KEY, nome TEXT);
CREATE TABLE trofei (id INTEGER PRIMARY KEY, giocatore_id INTEGER, trofeo TEXT);
INSERT INTO giocatori VALUES (1, 'Ada'), (2, 'Bob'), (3, 'Cid');
INSERT INTO trofei VALUES (1, 1, 'oro'), (2, 1, 'argento'), (3, 3, 'bronzo');
```

# Codice
```sql
SELECT g.nome, COUNT(t.id) AS trofei
FROM giocatori AS g
LEFT JOIN trofei AS t ON t.giocatore_id = g.id
GROUP BY g.nome
ORDER BY g.nome;
```

# Suggerimenti
1. Bob non ha trofei, ma con il `LEFT JOIN` compare comunque.
2. `COUNT(t.id)` non conta i NULL: per Bob fa 0.

# Soluzione
```
+------+--------+
| nome | trofei |
+------+--------+
| Ada  | 2      |
| Bob  | 0      |
| Cid  | 1      |
+------+--------+
(3 righe)
```
