---
title: "Due condizioni insieme: AND"
type: code
xp: 25
---

# Spiegazione
Con `AND` una riga resta solo se **entrambe** le condizioni sono vere:

```sql
SELECT nome FROM eroi WHERE classe = 'maga' AND oro > 300;
```

Ada è maga e ha 340 d'oro → resta. Elsa è maga ma ha 210 → esclusa.

# Esempio
```sql
SELECT nome FROM eroi WHERE citta = 'Roma' AND livello > 12;
```

# Esercizio
Mostra il `nome` dei **guerrieri** con livello **maggiore di 5**.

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
-- le colonne sono: nome
SELECT group_concat(name, ', ') = 'nome' FROM (SELECT name FROM pragma_table_info('risultato') ORDER BY cid);
-- il numero di righe è giusto
SELECT (SELECT COUNT(*) FROM risultato) = (SELECT COUNT(*) FROM (SELECT nome FROM eroi WHERE classe = 'guerriero' AND livello > 5));
-- le righe sono quelle giuste
SELECT NOT EXISTS (SELECT * FROM risultato EXCEPT SELECT * FROM (SELECT nome FROM eroi WHERE classe = 'guerriero' AND livello > 5)) AND NOT EXISTS (SELECT * FROM (SELECT nome FROM eroi WHERE classe = 'guerriero' AND livello > 5) EXCEPT SELECT * FROM risultato);
```

# Suggerimenti
1. Le due condizioni sono `classe = 'guerriero'` e `livello > 5`.
2. Uniscile con `AND`.

# Soluzione
```sql
SELECT nome FROM eroi WHERE classe = 'guerriero' AND livello > 5;
```
