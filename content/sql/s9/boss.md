---
title: "Boss: l'architetto della biblioteca"
type: boss
xp: 120
---

# Spiegazione
Progetta il database della biblioteca del castello, una fase alla volta. Scrivi tutte le istruzioni una sotto l'altra.

# Esempio
```sql
-- un'istruzione per riga, terminata da ;
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Leggi l'obiettivo della fase attuale nella lista qui sotto.

# Codice
```sql
-- scrivi qui le istruzioni, una fase dopo l'altra
```

# Fase 1
Crea la tabella `autori` (`id` intero chiave primaria, `nome` testo **obbligatorio e unico**) e inserisci gli autori `Ada` e `Linus`.

# Test 1
```sql
-- autori con id chiave primaria
SELECT pk = 1 FROM pragma_table_info('autori') WHERE name = 'id';
-- nome unico e obbligatorio
SELECT (SELECT "notnull" FROM pragma_table_info('autori') WHERE name = 'nome') = 1 AND (SELECT COUNT(*) FROM pragma_index_list('autori') WHERE "unique" = 1) >= 1;
-- due autori
SELECT COUNT(*) = 2 FROM autori;
```

# Suggerimenti 1
1. `CREATE TABLE autori (id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE);`
2. `INSERT INTO autori (nome) VALUES ('Ada'), ('Linus');`

# Fase 2
Crea la tabella `libri` (`id` chiave primaria, `titolo` obbligatorio, `pagine` intero **maggiore di 0**, `autore_id` che fa riferimento ad `autori(id)`) e inserisci `Bit e magia` (120 pagine, di Ada).

# Test 2
```sql
-- chiave esterna verso autori
SELECT COUNT(*) = 1 FROM pragma_foreign_key_list('libri') WHERE "table" = 'autori';
-- controllo sulle pagine
SELECT sql LIKE '%CHECK%' FROM sqlite_master WHERE name = 'libri';
-- il libro di Ada
SELECT COUNT(*) = 1 FROM libri AS l JOIN autori AS a ON a.id = l.autore_id WHERE a.nome = 'Ada' AND l.titolo = 'Bit e magia' AND l.pagine = 120;
```

# Suggerimenti 2
1. `pagine INTEGER CHECK (pagine > 0)` e `autore_id INTEGER REFERENCES autori(id)`
2. Ada ha id 1: `INSERT INTO libri (titolo, pagine, autore_id) VALUES ('Bit e magia', 120, 1);`

# Fase 3
Crea l'indice `idx_libri_autore` su `libri(autore_id)` e la vista `catalogo` con `titolo` e `autore` (il nome).

# Test 3
```sql
-- indice creato
SELECT COUNT(*) = 1 FROM pragma_index_list('libri') WHERE name = 'idx_libri_autore';
-- vista catalogo
SELECT COUNT(*) = 1 FROM catalogo WHERE titolo = 'Bit e magia' AND autore = 'Ada';
```

# Suggerimenti 3
1. `CREATE INDEX idx_libri_autore ON libri(autore_id);`
2. `CREATE VIEW catalogo AS SELECT l.titolo, a.nome AS autore FROM libri AS l JOIN autori AS a ON a.id = l.autore_id;`

# Suggerimenti
1. `CREATE TABLE autori (id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE);`
2. `INSERT INTO autori (nome) VALUES ('Ada'), ('Linus');`

# Soluzione
```sql
CREATE TABLE autori (id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE);
INSERT INTO autori (nome) VALUES ('Ada'), ('Linus');
CREATE TABLE libri (id INTEGER PRIMARY KEY, titolo TEXT NOT NULL, pagine INTEGER CHECK (pagine > 0), autore_id INTEGER REFERENCES autori(id));
INSERT INTO libri (titolo, pagine, autore_id) VALUES ('Bit e magia', 120, 1);
CREATE INDEX idx_libri_autore ON libri(autore_id);
CREATE VIEW catalogo AS SELECT l.titolo, a.nome AS autore FROM libri AS l JOIN autori AS a ON a.id = l.autore_id;
```
