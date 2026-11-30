---
title: Filtrare con WHERE
type: fill
xp: 20
---

# Spiegazione
Con `WHERE` tieni solo le righe che rispettano una **condizione**:

```sql
SELECT nome FROM eroi WHERE livello >= 10;
```

- confronti: `=`, `<>` (diverso), `<`, `>`, `<=`, `>=`
- combinazioni: `AND`, `OR`, `NOT`
- i testi vanno tra **apici singoli**: `WHERE classe = 'maga'`
- `LIKE 'A%'` cerca i testi che iniziano con A (`%` = qualsiasi cosa)

# Esempio
```sql
SELECT nome, oro FROM eroi WHERE oro > 100 AND classe <> 'maga';
```

# Esercizio
Completa la query per trovare il **nome** dei **guerrieri** con **più di 5** di livello.

# Dati
```sql
CREATE TABLE eroi (id INTEGER PRIMARY KEY, nome TEXT, classe TEXT, livello INTEGER, oro INTEGER);
INSERT INTO eroi VALUES
  (1, 'Ada', 'maga', 12, 340),
  (2, 'Brando', 'guerriero', 8, 120),
  (3, 'Cleo', 'ladra', 15, 990),
  (4, 'Dario', 'guerriero', 3, 15),
  (5, 'Elsa', 'maga', 7, 210),
  (6, 'Fabio', 'chierico', 10, 75);
```

# Codice
```sql
SELECT nome
FROM ___
WHERE classe = ___ ___ livello > ___;
```

# Test
```sql
-- una sola riga
SELECT COUNT(*) = 1 FROM risultato;
-- è Brando
SELECT nome = 'Brando' FROM risultato;
```

# Suggerimenti
1. La tabella è `eroi`; i testi vanno tra apici: `'guerriero'`.
2. Le due condizioni devono essere vere **entrambe**: si usa `AND`.
3. "Più di 5" si scrive `> 5`.

# Soluzione
```sql
SELECT nome
FROM eroi
WHERE classe = 'guerriero' AND livello > 5;
```
