---
title: CREATE TABLE e vincoli
type: code
xp: 30
---

# Spiegazione
Per creare una tabella si elencano le colonne con il loro **tipo** e i **vincoli** che i dati devono rispettare:

```sql
CREATE TABLE utenti (
  id INTEGER PRIMARY KEY,               -- identificatore unico (in SQLite si genera da solo)
  email TEXT NOT NULL UNIQUE,           -- obbligatoria e senza doppioni
  nome TEXT NOT NULL,
  eta INTEGER CHECK (eta >= 0),         -- regola personalizzata
  creato TEXT DEFAULT CURRENT_DATE      -- valore predefinito
);
```

I tipi principali in SQLite sono `INTEGER`, `REAL`, `TEXT` e `BLOB`. I vincoli proteggono il database dagli errori: se un `INSERT` li viola, viene rifiutato.

`DROP TABLE utenti;` cancella una tabella (con tutti i dati!).

# Esempio
```sql
CREATE TABLE tag (id INTEGER PRIMARY KEY, nome TEXT UNIQUE NOT NULL);
INSERT INTO tag (nome) VALUES ('sql');
```

# Esercizio
Crea la tabella `eroi` con:

- `id` intero, chiave primaria
- `nome` testo, obbligatorio e unico
- `livello` intero con valore predefinito `1` e che deve essere tra 1 e 99 (`CHECK`)
- `classe` testo obbligatorio

Poi inserisci l'eroe `Ada` di classe `maga` (senza indicare il livello).

# Codice
```sql
-- scrivi qui

```

# Test
```sql
-- id chiave primaria
SELECT pk = 1 FROM pragma_table_info('eroi') WHERE name = 'id';
-- nome obbligatorio
SELECT "notnull" = 1 FROM pragma_table_info('eroi') WHERE name = 'nome';
-- nome unico
SELECT COUNT(*) >= 1 FROM pragma_index_list('eroi') WHERE "unique" = 1;
-- classe obbligatoria
SELECT "notnull" = 1 FROM pragma_table_info('eroi') WHERE name = 'classe';
-- livello predefinito 1
SELECT livello = 1 FROM eroi WHERE nome = 'Ada';
-- vincolo CHECK presente
SELECT sql LIKE '%CHECK%' FROM sqlite_master WHERE name = 'eroi';
```

# Suggerimenti
1. `CREATE TABLE eroi (id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, ...);`
2. Per il livello: `livello INTEGER DEFAULT 1 CHECK (livello BETWEEN 1 AND 99)`.
3. `INSERT INTO eroi (nome, classe) VALUES ('Ada', 'maga');`

# Soluzione
```sql
CREATE TABLE eroi (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL UNIQUE,
  livello INTEGER DEFAULT 1 CHECK (livello BETWEEN 1 AND 99),
  classe TEXT NOT NULL
);
INSERT INTO eroi (nome, classe) VALUES ('Ada', 'maga');
```
