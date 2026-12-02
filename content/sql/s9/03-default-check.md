---
title: "Valori predefiniti e controlli"
type: code
xp: 25
---

# Spiegazione
- `DEFAULT valore` → il valore usato se nell'`INSERT` la colonna manca
- `CHECK (condizione)` → il database **rifiuta** i dati che non la rispettano

```sql
CREATE TABLE eroi (
  nome TEXT NOT NULL,
  livello INTEGER DEFAULT 1 CHECK (livello BETWEEN 1 AND 99)
);
```

# Esempio
```sql
CREATE TABLE negozio (articolo TEXT, quantita INTEGER DEFAULT 0 CHECK (quantita >= 0));
```

# Esercizio
Crea la tabella `pozioni` con `nome` (testo obbligatorio) e `scorte` (intero, **predefinito 10**, che non può essere **negativo**). Poi inserisci la pozione `cura` senza indicare le scorte.

# Codice
```sql
-- scrivi qui la tua query

```

# Test
```sql
-- la pozione cura ha 10 scorte
SELECT scorte = 10 FROM pozioni WHERE nome = 'cura';
-- c'è un vincolo CHECK
SELECT sql LIKE '%CHECK%' FROM sqlite_master WHERE name = 'pozioni';
-- nome obbligatorio
SELECT "notnull" = 1 FROM pragma_table_info('pozioni') WHERE name = 'nome';
```

# Suggerimenti
1. `scorte INTEGER DEFAULT 10 CHECK (scorte >= 0)`
2. Poi `INSERT INTO pozioni (nome) VALUES ('cura');`

# Soluzione
```sql
CREATE TABLE pozioni (nome TEXT NOT NULL, scorte INTEGER DEFAULT 10 CHECK (scorte >= 0));
INSERT INTO pozioni (nome) VALUES ('cura');
```
