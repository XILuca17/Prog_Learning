---
title: Transazioni
type: predict
xp: 30
---

# Spiegazione
Una **transazione** raggruppa più operazioni in un blocco "tutto o niente":

```sql
BEGIN;
UPDATE conti SET saldo = saldo - 100 WHERE id = 1;
UPDATE conti SET saldo = saldo + 100 WHERE id = 2;
COMMIT;      -- conferma tutto
```

Se qualcosa va storto si usa `ROLLBACK`, che **annulla** tutte le modifiche fatte dopo il `BEGIN`. Così un bonifico non può mai fermarsi a metà, togliendo i soldi da un conto senza aggiungerli all'altro.

Le transazioni garantiscono le proprietà **ACID**: Atomicità, Consistenza, Isolamento, Durabilità.

# Esempio
```sql
BEGIN;
DELETE FROM ordini;      -- ops!
ROLLBACK;                -- salvi: gli ordini sono tornati
```

# Esercizio
Prevedi la tabella restituita dall'ultima query dello script e compilala nell'editor qui sotto (nomi delle colonne nella prima riga, poi i valori).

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
DELETE FROM conti WHERE nome = 'Bob';
ROLLBACK;
SELECT nome, saldo FROM conti ORDER BY nome;
```

# Suggerimenti
1. La prima transazione viene confermata: Ada 70, Bob 80.
2. La seconda viene annullata con `ROLLBACK`: come se non fosse mai successa.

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
