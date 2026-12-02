---
title: "Creare una tabella"
type: code
xp: 25
---

# Spiegazione
`CREATE TABLE` crea una tabella nuova, con il **nome** e il **tipo** di ogni colonna:

```sql
CREATE TABLE pozioni (
  nome TEXT,
  effetto TEXT,
  prezzo INTEGER
);
```

Tipi principali: `INTEGER` (numeri interi), `REAL` (con la virgola), `TEXT` (testo).

# Esempio
```sql
CREATE TABLE mostri (nome TEXT, forza INTEGER);
```

# Esercizio
Crea la tabella `armi` con le colonne `nome` (testo), `danno` (intero) e `peso` (numero con la virgola).

# Codice
```sql
-- scrivi qui la tua query

```

# Test
```sql
-- la tabella armi esiste
SELECT COUNT(*) = 1 FROM sqlite_master WHERE type = 'table' AND name = 'armi';
-- colonne nome, danno, peso
SELECT group_concat(name, ',') = 'nome,danno,peso' FROM (SELECT name FROM pragma_table_info('armi') ORDER BY cid);
-- tipi TEXT, INTEGER, REAL
SELECT group_concat(upper(type), ',') = 'TEXT,INTEGER,REAL' FROM (SELECT type FROM pragma_table_info('armi') ORDER BY cid);
```

# Suggerimenti
1. Dentro le parentesi: `nome TIPO`, separati da virgole.
2. `CREATE TABLE armi (nome TEXT, danno INTEGER, peso REAL);`

# Soluzione
```sql
CREATE TABLE armi (nome TEXT, danno INTEGER, peso REAL);
```
