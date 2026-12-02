---
title: "Tutto o niente: le transazioni"
type: predict
xp: 20
---

# Spiegazione
Una **transazione** raggruppa più modifiche: o vanno a buon fine **tutte** o **nessuna**.

```sql
BEGIN;                                   -- inizia
UPDATE conti SET saldo = saldo - 30 WHERE nome = 'Ada';
UPDATE conti SET saldo = saldo + 30 WHERE nome = 'Bob';
COMMIT;                                  -- conferma
```

Con `ROLLBACK` al posto di `COMMIT` tutte le modifiche dalla `BEGIN` vengono **annullate**.

# Esempio
```sql
BEGIN; DELETE FROM conti; ROLLBACK; SELECT COUNT(*) FROM conti;
```

# Esercizio
Prevedi la tabella restituita dall'ultima query e compilala nell'editor (nomi delle colonne nella prima riga).

# Dati
```sql
CREATE TABLE conti (nome TEXT, saldo INTEGER);
INSERT INTO conti VALUES ('Ada', 100), ('Bob', 50);
```

# Codice
```sql
BEGIN;
UPDATE conti SET saldo = saldo - 30 WHERE nome = 'Ada';
UPDATE conti SET saldo = saldo + 30 WHERE nome = 'Bob';
COMMIT;
BEGIN;
UPDATE conti SET saldo = 0;
ROLLBACK;
SELECT nome, saldo FROM conti ORDER BY nome;
```

# Suggerimenti
1. La prima transazione è confermata: Ada 70, Bob 80.
2. La seconda è annullata con `ROLLBACK`.

# Soluzione
```
+------+-------+
| nome | saldo |
+------+-------+
| Ada  | 70    |
| Bob  | 80    |
+------+-------+
(2 righe)
```
