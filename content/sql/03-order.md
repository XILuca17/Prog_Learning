---
title: Ordinare e limitare
type: bug
xp: 25
---

# Spiegazione
`ORDER BY` ordina il risultato:

- `ORDER BY oro` dal più piccolo al più grande (crescente, `ASC`)
- `ORDER BY oro DESC` dal più grande al più piccolo (decrescente)

`LIMIT n` tiene solo le prime `n` righe.

L'ordine delle parti di una query è sempre: `SELECT … FROM … WHERE … ORDER BY … LIMIT …`

# Esempio
```sql
SELECT nome, livello FROM eroi ORDER BY livello DESC LIMIT 2;
```

# Esercizio
Vogliamo la **classifica dei 3 eroi più ricchi** (nome e oro), dal più ricco. La query qui sotto ha dei bug: correggila.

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
SELECT nome, oro
FROM eroi
LIMIT 3
ORDER BY oro;
```

# Test
```sql
-- tre righe
SELECT COUNT(*) = 3 FROM risultato;
-- ordine giusto: Cleo, Ada, Elsa
SELECT group_concat(nome, ',') = 'Cleo,Ada,Elsa' FROM risultato;
```

# Suggerimenti
1. `ORDER BY` va **prima** di `LIMIT`.
2. Per avere i più ricchi per primi serve l'ordine decrescente: `DESC`.

# Soluzione
```sql
SELECT nome, oro
FROM eroi
ORDER BY oro DESC
LIMIT 3;
```
