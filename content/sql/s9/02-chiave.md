---
title: "Chiave primaria e NOT NULL"
type: code
xp: 25
---

# Spiegazione
- `PRIMARY KEY` → la colonna **identifica** ogni riga (niente doppioni). Un `INTEGER PRIMARY KEY` si numera da solo.
- `NOT NULL` → la colonna è **obbligatoria**.

```sql
CREATE TABLE gilde (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL
);
```

# Esempio
```sql
CREATE TABLE draghi (id INTEGER PRIMARY KEY, nome TEXT NOT NULL, colore TEXT);
```

# Esercizio
Crea la tabella `missioni` con `id` (intero, chiave primaria), `titolo` (testo **obbligatorio**) e `ricompensa` (intero).

# Codice
```sql
-- scrivi qui la tua query

```

# Test
```sql
-- id è la chiave primaria
SELECT pk = 1 FROM pragma_table_info('missioni') WHERE name = 'id';
-- titolo obbligatorio
SELECT "notnull" = 1 FROM pragma_table_info('missioni') WHERE name = 'titolo';
-- ricompensa intera
SELECT upper(type) = 'INTEGER' FROM pragma_table_info('missioni') WHERE name = 'ricompensa';
```

# Suggerimenti
1. `id INTEGER PRIMARY KEY`
2. `titolo TEXT NOT NULL`

# Soluzione
```sql
CREATE TABLE missioni (id INTEGER PRIMARY KEY, titolo TEXT NOT NULL, ricompensa INTEGER);
```
