---
title: EXISTS e operazioni sugli insiemi
type: order
xp: 30
---

# Spiegazione
`EXISTS (sottoquery)` è vero se la sottoquery restituisce **almeno una** riga. È efficiente e chiaro per domande come "ha almeno un ordine?":

```sql
SELECT nome FROM clienti c
WHERE EXISTS (SELECT 1 FROM ordini o WHERE o.cliente_id = c.id);
```

Gli **operatori sugli insiemi** combinano i risultati di due query con le stesse colonne:

- `UNION` (unione, senza doppioni) / `UNION ALL` (con doppioni)
- `INTERSECT` (righe presenti in entrambe)
- `EXCEPT` (righe della prima che non sono nella seconda)

# Esempio
```sql
SELECT email FROM iscritti_newsletter
EXCEPT
SELECT email FROM disiscritti;
```

# Esercizio
Riordina le righe della query che trova i giocatori (colonna `nome`) che hanno giocato **sia** a `Pixel Quest` **sia** a `Byte Racer`, ma che **non** sono stati segnalati, in ordine alfabetico.

# Dati
```sql
CREATE TABLE partite (nome TEXT, gioco TEXT);
CREATE TABLE segnalati (nome TEXT);
INSERT INTO partite VALUES ('Ada', 'Pixel Quest'), ('Ada', 'Byte Racer'), ('Bob', 'Pixel Quest'), ('Cid', 'Byte Racer'), ('Cid', 'Pixel Quest'), ('Dea', 'Pixel Quest'), ('Dea', 'Byte Racer');
INSERT INTO segnalati VALUES ('Dea');
```

# Codice
```sql
SELECT nome FROM partite WHERE gioco = 'Pixel Quest'
INTERSECT
SELECT nome FROM partite WHERE gioco = 'Byte Racer'
EXCEPT
SELECT nome FROM segnalati
ORDER BY nome;
```

# Test
```sql
-- Ada e Cid
SELECT group_concat(nome, ',') = 'Ada,Cid' FROM risultato;
```

# Suggerimenti
1. Prima le due query unite da `INTERSECT` (chi ha giocato a entrambi).
2. Poi `EXCEPT` con i segnalati.
3. L'`ORDER BY` va alla fine dell'intera combinazione.

# Soluzione
```sql
SELECT nome FROM partite WHERE gioco = 'Pixel Quest'
INTERSECT
SELECT nome FROM partite WHERE gioco = 'Byte Racer'
EXCEPT
SELECT nome FROM segnalati
ORDER BY nome;
```
