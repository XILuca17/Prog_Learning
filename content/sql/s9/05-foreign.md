---
title: "Collegare tabelle: FOREIGN KEY"
type: code
xp: 25
---

# Spiegazione
`REFERENCES tabella(colonna)` dichiara una **chiave esterna**: il valore deve esistere nell'altra tabella.

```sql
CREATE TABLE membri (
  nome TEXT,
  gilda_id INTEGER REFERENCES gilde(id)
);
```

In SQLite il controllo si attiva con `PRAGMA foreign_keys = ON;` (da scrivere all'inizio).

# Esempio
```sql
CREATE TABLE ordini (id INTEGER PRIMARY KEY, cliente_id INTEGER REFERENCES clienti(id));
```

# Esercizio
Attiva le chiavi esterne, crea la tabella `membri` con `nome` (testo) e `gilda_id` che fa riferimento a `gilde(id)`, e inserisci `Ada` nella gilda 2.

# Dati
```sql
CREATE TABLE gilde (id INTEGER PRIMARY KEY, nome TEXT NOT NULL);
INSERT INTO gilde VALUES (1, 'Lupi'), (2, 'Falchi');
```

# Codice
```sql
-- scrivi qui la tua query

```

# Test
```sql
-- chiave esterna verso gilde
SELECT COUNT(*) = 1 FROM pragma_foreign_key_list('membri') WHERE "table" = 'gilde';
-- Ada nei Falchi
SELECT g.nome = 'Falchi' FROM membri AS m JOIN gilde AS g ON g.id = m.gilda_id WHERE m.nome = 'Ada';
```

# Suggerimenti
1. `gilda_id INTEGER REFERENCES gilde(id)`
2. `INSERT INTO membri VALUES ('Ada', 2);`

# Soluzione
```sql
PRAGMA foreign_keys = ON;
CREATE TABLE membri (nome TEXT, gilda_id INTEGER REFERENCES gilde(id));
INSERT INTO membri VALUES ('Ada', 2);
```
