---
title: Il valore NULL
type: bug
xp: 25
---

# Spiegazione
`NULL` significa "valore **sconosciuto** o mancante". È speciale:

- non è uguale a niente, nemmeno a sé stesso: `voto = NULL` è sempre "sconosciuto", mai vero!
- per controllarlo si usa `IS NULL` o `IS NOT NULL`
- `COALESCE(voto, 0)` restituisce il primo valore non NULL della lista
- le funzioni di aggregazione (`AVG`, `SUM`, `COUNT(colonna)`) **ignorano** i NULL; `COUNT(*)` conta tutte le righe

# Esempio
```sql
SELECT titolo, COALESCE(voto, 'n.d.') AS voto FROM giochi;
```

# Esercizio
La query dovrebbe elencare i giochi **senza voto** (colonna `titolo`) e, in una seconda colonna `stimato`, il voto stimato `5` per tutti. Ma restituisce zero righe: correggila.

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
SELECT titolo, COALESCE(voto) AS stimato
FROM giochi
WHERE voto = NULL
ORDER BY titolo;
```

# Test
```sql
-- due giochi senza voto
SELECT COUNT(*) = 2 FROM risultato;
-- in ordine alfabetico
SELECT group_concat(titolo, ',') = 'Code Dungeon,Retro Kart' FROM risultato;
-- voto stimato 5
SELECT SUM(stimato = 5) = 2 FROM risultato;
```

# Suggerimenti
1. `= NULL` non è mai vero: serve `IS NULL`.
2. `COALESCE` deve ricevere anche il valore di riserva: `COALESCE(voto, 5)`.

# Soluzione
```sql
SELECT titolo, COALESCE(voto, 5) AS stimato
FROM giochi
WHERE voto IS NULL
ORDER BY titolo;
```
