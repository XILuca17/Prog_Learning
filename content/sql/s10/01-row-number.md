---
title: "Numerare le righe: ROW_NUMBER"
type: code
xp: 25
---

# Spiegazione
Le **funzioni finestra** calcolano un valore per ogni riga guardando anche le altre, **senza** raggrupparle. `ROW_NUMBER()` numera le righe in un ordine:

```sql
SELECT nome, oro, ROW_NUMBER() OVER (ORDER BY oro DESC) AS posizione
FROM eroi;
```

`OVER (ORDER BY …)` dice in che ordine contare.

# Esempio
```sql
SELECT nome, ROW_NUMBER() OVER (ORDER BY nome) AS n FROM eroi;
```

# Esercizio
Mostra `nome`, `livello` e `posto`: la posizione in classifica per livello **decrescente** (a parità, per nome). Ordina il risultato per `posto`.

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
-- le colonne sono: nome, livello, posto
SELECT group_concat(name, ', ') = 'nome, livello, posto' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, livello, ROW_NUMBER() OVER (ORDER BY livello DESC, nome) AS posto FROM eroi ORDER BY posto));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, livello, ROW_NUMBER() OVER (ORDER BY livello DESC, nome) AS posto FROM eroi ORDER BY posto)) AND NOT EXISTS (SELECT * FROM (SELECT nome, livello, ROW_NUMBER() OVER (ORDER BY livello DESC, nome) AS posto FROM eroi ORDER BY posto) EXCEPT SELECT * FROM risultato);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(livello) || '|' || quote(posto) AS k FROM risultato)) = (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(livello) || '|' || quote(posto) AS k FROM (SELECT nome, livello, ROW_NUMBER() OVER (ORDER BY livello DESC, nome) AS posto FROM eroi ORDER BY posto)));
```

# Suggerimenti
1. `ROW_NUMBER() OVER (ORDER BY livello DESC, nome) AS posto`
2. Alla fine `ORDER BY posto`.

# Soluzione
```sql
SELECT nome, livello, ROW_NUMBER() OVER (ORDER BY livello DESC, nome) AS posto FROM eroi ORDER BY posto;
```
