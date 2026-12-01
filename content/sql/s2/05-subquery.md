---
title: Sottoquery
type: order
xp: 30
---

# Spiegazione
Una **sottoquery** è una query dentro un'altra, tra parentesi. Si può usare:

- come valore: `WHERE prezzo > (SELECT AVG(prezzo) FROM giochi)`
- come lista: `WHERE id IN (SELECT gioco_id FROM vendite)`
- come tabella: `FROM (SELECT ...) AS t`
- con `EXISTS`: `WHERE EXISTS (SELECT 1 FROM recensioni r WHERE r.gioco_id = g.id)`

Le sottoquery che usano colonne della query esterna si dicono **correlate** e vengono calcolate per ogni riga.

# Esempio
```sql
SELECT titolo FROM giochi WHERE voto = (SELECT MAX(voto) FROM giochi);
```

# Esercizio
Riordina le righe della query che mostra `titolo` e `prezzo` dei giochi che costano **più della media del loro genere**, ordinati per prezzo decrescente.

# Dati
```sql
CREATE TABLE giochi (id INTEGER PRIMARY KEY, titolo TEXT, genere TEXT, anno INTEGER, prezzo REAL, voto INTEGER);
INSERT INTO giochi VALUES
  (1, 'Pixel Quest', 'avventura', 2019, 19.99, 8),
  (2, 'Byte Racer', 'corse', 2021, 29.99, 7),
  (3, 'Code Dungeon', 'avventura', 2023, 24.99, NULL),
  (4, 'Slime Party', 'party', 2020, 9.99, 6),
  (5, 'Dragon Bits', 'gdr', 2022, 39.99, 9),
  (6, 'Pixel Quest 2', 'avventura', 2024, 29.99, 9),
  (7, 'Retro Kart', 'corse', 2018, 14.99, NULL);
```

# Codice
```sql
SELECT g.titolo, g.prezzo
FROM giochi AS g
WHERE g.prezzo > (
  SELECT AVG(x.prezzo)
  FROM giochi AS x
  WHERE x.genere = g.genere
)
ORDER BY g.prezzo DESC;
```

# Test
```sql
-- due giochi sopra la media del genere
SELECT COUNT(*) = 2 FROM risultato;
-- Byte Racer e Pixel Quest 2
SELECT group_concat(titolo, ',') = 'Byte Racer,Pixel Quest 2' OR group_concat(titolo, ',') = 'Pixel Quest 2,Byte Racer' FROM risultato;
```

# Suggerimenti
1. La query esterna ha SELECT, FROM e WHERE; la sottoquery sta tra le parentesi del WHERE.
2. La sottoquery ha il suo SELECT, FROM e WHERE (correlato con `g.genere`).
3. L'`ORDER BY` viene dopo la parentesi di chiusura.

# Soluzione
```sql
SELECT g.titolo, g.prezzo
FROM giochi AS g
WHERE g.prezzo > (
  SELECT AVG(x.prezzo)
  FROM giochi AS x
  WHERE x.genere = g.genere
)
ORDER BY g.prezzo DESC;
```
