---
title: "Gruppi ordinati"
type: code
xp: 25
---

# Spiegazione
Dopo `GROUP BY` puoi ordinare i gruppi con `ORDER BY`, anche usando l'**alias** di un aggregato:

```sql
SELECT classe, COUNT(*) AS quanti
FROM eroi
GROUP BY classe
ORDER BY quanti DESC;
```

L'ordine delle parti è: `SELECT … FROM … WHERE … GROUP BY … ORDER BY … LIMIT …`

# Esempio
```sql
SELECT citta, MAX(livello) AS top FROM eroi GROUP BY citta ORDER BY top DESC;
```

# Esercizio
Per ogni `classe`, mostra il **livello medio** (colonna `media`), dalla classe con media **più alta**; a parità di media, in ordine alfabetico di classe.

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
-- le colonne sono: classe, media
SELECT group_concat(name, ', ') = 'classe, media' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT classe, AVG(livello) AS media FROM eroi GROUP BY classe ORDER BY media DESC, classe));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT classe, AVG(livello) AS media FROM eroi GROUP BY classe ORDER BY media DESC, classe)) AND NOT EXISTS (SELECT * FROM (SELECT classe, AVG(livello) AS media FROM eroi GROUP BY classe ORDER BY media DESC, classe) EXCEPT SELECT * FROM risultato);
-- le righe sono nell'ordine giusto
SELECT (SELECT group_concat(k, ';') FROM (SELECT quote(classe) || '|' || quote(media) AS k FROM risultato)) = (SELECT group_concat(k, ';') FROM (SELECT quote(classe) || '|' || quote(media) AS k FROM (SELECT classe, AVG(livello) AS media FROM eroi GROUP BY classe ORDER BY media DESC, classe)));
```

# Suggerimenti
1. `GROUP BY classe`, poi `ORDER BY media DESC, classe`.
2. Ladre e chierici hanno la stessa media: il secondo criterio decide chi viene prima.

# Soluzione
```sql
SELECT classe, AVG(livello) AS media FROM eroi GROUP BY classe ORDER BY media DESC, classe;
```
