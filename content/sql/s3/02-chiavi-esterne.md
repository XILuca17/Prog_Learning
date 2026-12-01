---
title: Chiavi esterne e relazioni
type: fill
xp: 30
---

# Spiegazione
Una **chiave esterna** (`FOREIGN KEY`) collega una riga a una riga di un'altra tabella e impedisce i collegamenti "orfani":

```sql
CREATE TABLE autori (id INTEGER PRIMARY KEY, nome TEXT);
CREATE TABLE libri (
  id INTEGER PRIMARY KEY,
  titolo TEXT,
  autore_id INTEGER REFERENCES autori(id) ON DELETE CASCADE
);
```

- `REFERENCES autori(id)`: `autore_id` deve essere un id esistente in `autori`
- `ON DELETE CASCADE`: se cancelli l'autore, si cancellano anche i suoi libri (alternative: `SET NULL`, `RESTRICT`)

Le relazioni **molti-a-molti** (studenti ↔ corsi) usano una tabella "ponte" con due chiavi esterne.

In SQLite il controllo va attivato con `PRAGMA foreign_keys = ON;`.

# Esempio
```sql
CREATE TABLE iscrizioni (
  studente_id INTEGER REFERENCES studenti(id),
  corso_id INTEGER REFERENCES corsi(id),
  PRIMARY KEY (studente_id, corso_id)
);
```

# Esercizio
Completa lo schema: ogni `missione` appartiene a una `gilda`; cancellando una gilda si cancellano le sue missioni.

# Codice
```sql
PRAGMA foreign_keys = ___;

CREATE TABLE gilde (
  id INTEGER ___ KEY,
  nome TEXT NOT NULL
);

CREATE TABLE missioni (
  id INTEGER PRIMARY KEY,
  titolo TEXT NOT NULL,
  gilda_id INTEGER NOT NULL ___ gilde(id) ON DELETE ___
);

INSERT INTO gilde VALUES (1, 'Draghi'), (2, 'Folletti');
INSERT INTO missioni VALUES (1, 'Salva il villaggio', 1), (2, 'Trova la gemma', 1), (3, 'Ripara il ponte', 2);
DELETE FROM gilde WHERE id = 1;
```

# Test
```sql
-- chiave esterna dichiarata verso gilde
SELECT COUNT(*) = 1 FROM pragma_foreign_key_list('missioni') WHERE "table" = 'gilde' AND on_delete = 'CASCADE';
-- le missioni della gilda cancellata sono sparite
SELECT COUNT(*) = 1 FROM missioni;
-- resta quella dei Folletti
SELECT titolo = 'Ripara il ponte' FROM missioni;
```

# Suggerimenti
1. Il controllo delle chiavi esterne si attiva con `ON`.
2. La chiave primaria si scrive `PRIMARY KEY`.
3. Il collegamento si scrive `REFERENCES gilde(id)` e la cancellazione a catena `CASCADE`.

# Soluzione
```sql
PRAGMA foreign_keys = ON;

CREATE TABLE gilde (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL
);

CREATE TABLE missioni (
  id INTEGER PRIMARY KEY,
  titolo TEXT NOT NULL,
  gilda_id INTEGER NOT NULL REFERENCES gilde(id) ON DELETE CASCADE
);

INSERT INTO gilde VALUES (1, 'Draghi'), (2, 'Folletti');
INSERT INTO missioni VALUES (1, 'Salva il villaggio', 1), (2, 'Trova la gemma', 1), (3, 'Ripara il ponte', 2);
DELETE FROM gilde WHERE id = 1;
```
