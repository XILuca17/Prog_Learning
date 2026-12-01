---
title: ALTER TABLE e indici
type: bug
xp: 30
---

# Spiegazione
I database cambiano nel tempo. Con `ALTER TABLE` si modifica una tabella esistente:

```sql
ALTER TABLE giochi ADD COLUMN pegi INTEGER DEFAULT 3;     -- nuova colonna
ALTER TABLE giochi RENAME COLUMN voto TO punteggio;       -- rinomina
ALTER TABLE giochi RENAME TO videogiochi;                 -- rinomina la tabella
```

Un **indice** velocizza le ricerche su una colonna, come l'indice analitico di un libro:

```sql
CREATE INDEX idx_giochi_genere ON giochi(genere);
CREATE UNIQUE INDEX idx_email ON utenti(email);           -- anche un vincolo di unicità
```

Gli indici rendono più veloci `WHERE`, `JOIN` e `ORDER BY`, ma occupano spazio e rallentano un po' gli inserimenti: si creano sulle colonne usate spesso nelle ricerche.

# Esempio
```sql
EXPLAIN QUERY PLAN SELECT * FROM giochi WHERE genere = 'corse';
-- mostra se il database usa l'indice
```

# Esercizio
Lo script deve aggiungere alla tabella `giocatori` la colonna `paese` (testo, predefinito `'IT'`), creare un indice **unico** sul `nickname` e impostare il paese `'FR'` per `Bob`. Ci sono degli errori: correggili.

# Dati
```sql
CREATE TABLE giocatori (id INTEGER PRIMARY KEY, nickname TEXT, punti INTEGER);
INSERT INTO giocatori VALUES (1, 'Ada', 50), (2, 'Bob', 30);
```

# Codice
```sql
ALTER TABLE giocatori ADD paese TEXT DEFAULT IT;
CREATE INDEX idx_nick ON giocatori;
UPDATE giocatori SET paese = 'FR' WHERE nickname = 'bob';
```

# Test
```sql
-- colonna paese con predefinito
SELECT COUNT(*) = 1 FROM pragma_table_info('giocatori') WHERE name = 'paese' AND dflt_value = '''IT''';
-- Ada è IT
SELECT paese = 'IT' FROM giocatori WHERE nickname = 'Ada';
-- Bob è FR
SELECT paese = 'FR' FROM giocatori WHERE nickname = 'Bob';
-- indice unico sul nickname
SELECT COUNT(*) = 1 FROM pragma_index_list('giocatori') AS i JOIN pragma_index_info(i.name) AS c WHERE i."unique" = 1 AND c.name = 'nickname';
```

# Suggerimenti
1. I valori di testo vanno tra apici: `DEFAULT 'IT'`.
2. Un indice unico si crea con `CREATE UNIQUE INDEX nome ON tabella(colonna)`: mancano sia `UNIQUE` sia la colonna tra parentesi.
3. In SQLite il confronto tra stringhe con `=` distingue maiuscole e minuscole: il nickname è `'Bob'`.

# Soluzione
```sql
ALTER TABLE giocatori ADD paese TEXT DEFAULT 'IT';
CREATE UNIQUE INDEX idx_nick ON giocatori(nickname);
UPDATE giocatori SET paese = 'FR' WHERE nickname = 'Bob';
```
