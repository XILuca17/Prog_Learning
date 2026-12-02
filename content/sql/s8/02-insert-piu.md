---
title: "Più righe e colonne mancanti"
type: code
xp: 25
---

# Spiegazione
Con un solo `INSERT` puoi aggiungere **più righe**, separando i gruppi di valori con virgole:

```sql
INSERT INTO eroi (nome, classe) VALUES ('Max', 'mago'), ('Noa', 'ladra');
```

Le colonne che non indichi restano `NULL` (o prendono il valore predefinito della tabella).

# Esempio
```sql
INSERT INTO eroi (nome, classe, livello) VALUES ('Ugo', 'guerriero', 1), ('Vera', 'maga', 1);
```

# Esercizio
Con **un solo** `INSERT` aggiungi due reclute senza città e senza oro: `Teo` (`guerriero`, livello 1) e `Uma` (`maga`, livello 2).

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
-- due eroi in più
SELECT COUNT(*) = 10 FROM eroi;
-- Teo e Uma con i livelli giusti
SELECT COUNT(*) = 2 FROM eroi WHERE (nome = 'Teo' AND classe = 'guerriero' AND livello = 1) OR (nome = 'Uma' AND classe = 'maga' AND livello = 2);
-- niente città né oro
SELECT COUNT(*) = 2 FROM eroi WHERE nome IN ('Teo', 'Uma') AND citta IS NULL AND oro IS NULL;
```

# Suggerimenti
1. Indica solo le colonne `nome, classe, livello`.
2. `VALUES ('Teo', 'guerriero', 1), ('Uma', 'maga', 2);`

# Soluzione
```sql
INSERT INTO eroi (nome, classe, livello) VALUES ('Teo', 'guerriero', 1), ('Uma', 'maga', 2);
```
