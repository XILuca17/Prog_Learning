---
title: "Modificare una tabella e gli indici"
type: code
xp: 25
---

# Spiegazione
- `ALTER TABLE tabella ADD COLUMN colonna TIPO` aggiunge una colonna a una tabella esistente.
- `CREATE INDEX nome ON tabella(colonna)` crea un **indice**: come l'indice di un libro, rende velocissime le ricerche su quella colonna.

```sql
ALTER TABLE eroi ADD COLUMN gilda TEXT;
CREATE INDEX idx_eroi_classe ON eroi(classe);
```

# Esempio
```sql
ALTER TABLE eroi ADD COLUMN titolo TEXT DEFAULT 'recluta';
```

# Esercizio
Aggiungi agli eroi la colonna `fama` (intero, predefinito `0`) e crea l'indice `idx_eroi_citta` sulla colonna `citta`.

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
-- colonna fama con 0
SELECT SUM(fama) = 0 AND COUNT(fama) = 8 FROM eroi;
-- indice sulla città
SELECT COUNT(*) = 1 FROM pragma_index_list('eroi') AS i JOIN pragma_index_info(i.name) AS c WHERE i.name = 'idx_eroi_citta' AND c.name = 'citta';
```

# Suggerimenti
1. `ALTER TABLE eroi ADD COLUMN fama INTEGER DEFAULT 0;`
2. `CREATE INDEX idx_eroi_citta ON eroi(citta);`

# Soluzione
```sql
ALTER TABLE eroi ADD COLUMN fama INTEGER DEFAULT 0;
CREATE INDEX idx_eroi_citta ON eroi(citta);
```
