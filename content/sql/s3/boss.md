---
title: "Boss: la biblioteca del regno"
type: boss
xp: 140
---

# Spiegazione
Il Bibliotecario di Pietra vuole un database **progettato bene**, che non permetta mai dati sbagliati. Dovrai creare lo schema, riempirlo rispettando i vincoli e preparare una vista per il bancone dei prestiti.

# Esempio
```sql
CREATE TABLE a (id INTEGER PRIMARY KEY);
CREATE TABLE b (a_id INTEGER REFERENCES a(id));
```

# Esercizio
Scrivi tutto nel codice: lo schema, i dati e la vista. Ogni fase controlla una parte.

# Codice
```sql
PRAGMA foreign_keys = ON;

-- scrivi qui

```

# Fase 1
Crea le tabelle:

- `libri(id INTEGER PRIMARY KEY, titolo TEXT NOT NULL, copie INTEGER NOT NULL CHECK (copie >= 0))`
- `soci(id INTEGER PRIMARY KEY, nome TEXT NOT NULL, email TEXT UNIQUE NOT NULL)`
- `prestiti(id INTEGER PRIMARY KEY, libro_id ..., socio_id ..., restituito INTEGER DEFAULT 0)` con le chiavi esterne verso `libri` e `soci`

# Test 1
```sql
-- tre tabelle
SELECT COUNT(*) = 3 FROM sqlite_master WHERE type = 'table' AND name IN ('libri', 'soci', 'prestiti');
-- due chiavi esterne in prestiti
SELECT COUNT(*) = 2 FROM pragma_foreign_key_list('prestiti');
-- email unica
SELECT COUNT(*) >= 1 FROM pragma_index_list('soci') WHERE "unique" = 1;
-- CHECK sulle copie
SELECT sql LIKE '%CHECK%' FROM sqlite_master WHERE name = 'libri';
-- restituito predefinito 0
SELECT dflt_value = '0' FROM pragma_table_info('prestiti') WHERE name = 'restituito';
```

# Fase 2
Inserisci i dati: i libri `(1, 'Il codice segreto', 2)` e `(2, 'Draghi in SQL', 1)`, i soci `(1, 'Ada', 'ada@regno.it')` e `(2, 'Bob', 'bob@regno.it')`, e tre prestiti: Ada prende entrambi i libri, Bob prende il libro 1. Poi segna come restituito il prestito di Ada del libro 2.

# Test 2
```sql
-- 2 libri, 2 soci, 3 prestiti
SELECT (SELECT COUNT(*) FROM libri) = 2 AND (SELECT COUNT(*) FROM soci) = 2 AND (SELECT COUNT(*) FROM prestiti) = 3;
-- prestiti di Ada: 2
SELECT COUNT(*) = 2 FROM prestiti WHERE socio_id = 1;
-- un solo prestito restituito, quello del libro 2
SELECT COUNT(*) = 1 FROM prestiti WHERE restituito = 1 AND libro_id = 2 AND socio_id = 1;
-- nessun collegamento orfano
SELECT COUNT(*) = 0 FROM pragma_foreign_key_check;
```

# Fase 3
Crea la vista `disponibilita` con `titolo` e `disponibili` per ogni libro: le copie meno i prestiti **non** restituiti.

# Test 3
```sql
-- due righe
SELECT COUNT(*) = 2 FROM disponibilita;
-- Il codice segreto: 2 copie, 2 in prestito → 0
SELECT disponibili = 0 FROM disponibilita WHERE titolo = 'Il codice segreto';
-- Draghi in SQL: restituito → 1
SELECT disponibili = 1 FROM disponibilita WHERE titolo = 'Draghi in SQL';
```

# Suggerimenti
1. In `prestiti`: `libro_id INTEGER NOT NULL REFERENCES libri(id)` e `socio_id INTEGER NOT NULL REFERENCES soci(id)`.
2. Per segnare la restituzione: `UPDATE prestiti SET restituito = 1 WHERE socio_id = 1 AND libro_id = 2;`
3. Per la vista: `LEFT JOIN prestiti ... AND p.restituito = 0` dalla tabella `libri`, poi `l.copie - COUNT(p.id) AS disponibili` con `GROUP BY l.id`.

# Soluzione
```sql
PRAGMA foreign_keys = ON;

CREATE TABLE libri (
  id INTEGER PRIMARY KEY,
  titolo TEXT NOT NULL,
  copie INTEGER NOT NULL CHECK (copie >= 0)
);
CREATE TABLE soci (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL,
  email TEXT UNIQUE NOT NULL
);
CREATE TABLE prestiti (
  id INTEGER PRIMARY KEY,
  libro_id INTEGER NOT NULL REFERENCES libri(id),
  socio_id INTEGER NOT NULL REFERENCES soci(id),
  restituito INTEGER DEFAULT 0
);

INSERT INTO libri VALUES (1, 'Il codice segreto', 2), (2, 'Draghi in SQL', 1);
INSERT INTO soci VALUES (1, 'Ada', 'ada@regno.it'), (2, 'Bob', 'bob@regno.it');
INSERT INTO prestiti (libro_id, socio_id) VALUES (1, 1), (2, 1), (1, 2);
UPDATE prestiti SET restituito = 1 WHERE socio_id = 1 AND libro_id = 2;

CREATE VIEW disponibilita AS
SELECT l.titolo, l.copie - COUNT(p.id) AS disponibili
FROM libri AS l
LEFT JOIN prestiti AS p ON p.libro_id = l.id AND p.restituito = 0
GROUP BY l.id;
```
