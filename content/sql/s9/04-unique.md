---
title: "Niente doppioni: UNIQUE"
type: code
xp: 25
---

# Spiegazione
`UNIQUE` vieta che due righe abbiano lo **stesso valore** in quella colonna (pensa agli username):

```sql
CREATE TABLE giocatori (
  id INTEGER PRIMARY KEY,
  nickname TEXT UNIQUE NOT NULL
);
```

Un secondo `INSERT` con lo stesso nickname viene rifiutato con un errore.

# Esempio
```sql
CREATE TABLE tessere (codice TEXT UNIQUE, intestatario TEXT);
```

# Esercizio
Crea la tabella `utenti` con `id` (chiave primaria intera) ed `email` (testo **unico** e obbligatorio). Inserisci l'utente con email `ada@pixel.it`.

# Codice
```sql
-- scrivi qui la tua query

```

# Test
```sql
-- email unica
SELECT COUNT(*) >= 1 FROM pragma_index_list('utenti') WHERE "unique" = 1;
-- email obbligatoria
SELECT "notnull" = 1 FROM pragma_table_info('utenti') WHERE name = 'email';
-- Ada c'è
SELECT COUNT(*) = 1 FROM utenti WHERE email = 'ada@pixel.it';
```

# Suggerimenti
1. `email TEXT UNIQUE NOT NULL`
2. `INSERT INTO utenti (email) VALUES ('ada@pixel.it');`

# Soluzione
```sql
CREATE TABLE utenti (id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL);
INSERT INTO utenti (email) VALUES ('ada@pixel.it');
```
