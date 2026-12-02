---
title: "Ordinare su più colonne"
type: code
xp: 25
---

# Spiegazione
Se due righe hanno lo stesso valore, puoi dire come ordinarle con una **seconda colonna**:

```sql
SELECT classe, nome FROM eroi ORDER BY classe, nome;
```

Prima per classe; a parità di classe, per nome. Ogni colonna può avere il suo `DESC`: `ORDER BY livello DESC, nome`.

# Esempio
```sql
SELECT citta, nome FROM eroi ORDER BY citta, nome;
```

# Esercizio
Mostra `nome` e `livello` di tutti gli eroi, dal livello più **alto**; a **parità di livello**, in ordine **alfabetico** di nome.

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
-- le colonne sono: nome, livello
SELECT group_concat(name, ', ') = 'nome, livello' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome, livello FROM eroi ORDER BY livello DESC, nome));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome, livello FROM eroi ORDER BY livello DESC, nome)) AND NOT EXISTS (SELECT * FROM (SELECT nome, livello FROM eroi ORDER BY livello DESC, nome) EXCEPT SELECT * FROM risultato);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(livello) AS k FROM risultato)) = (SELECT group_concat(k, ';') FROM (SELECT quote(nome) || '|' || quote(livello) AS k FROM (SELECT nome, livello FROM eroi ORDER BY livello DESC, nome)));
```

# Suggerimenti
1. Ada e Ivo hanno entrambi livello 12: chi viene prima?
2. `ORDER BY livello DESC, nome`

# Soluzione
```sql
SELECT nome, livello FROM eroi ORDER BY livello DESC, nome;
```
