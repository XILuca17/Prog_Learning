---
title: UPSERT e funzioni
type: bug
xp: 30
---

# Spiegazione
**UPSERT** = "inserisci, oppure aggiorna se esiste già". In SQLite si scrive con `ON CONFLICT`:

```sql
INSERT INTO punteggi (nome, punti) VALUES ('Ada', 10)
ON CONFLICT(nome) DO UPDATE SET punti = punti + excluded.punti;
```

`excluded` indica i valori che si stava tentando di inserire. Il conflitto deve riguardare una colonna con vincolo `UNIQUE` o `PRIMARY KEY`.

Funzioni utili:

- testo: `UPPER`, `LOWER`, `LENGTH`, `SUBSTR(s, inizio, lunghezza)`, `REPLACE`, `TRIM`, `||` per unire
- numeri: `ROUND(x, 2)`, `ABS`, `MAX`, `MIN`
- date: `DATE('now')`, `DATE('2026-12-01', '+7 days')`, `STRFTIME('%Y', data)`

# Esempio
```sql
SELECT UPPER(SUBSTR(nome, 1, 3)) || '-' || STRFTIME('%Y', iscritto) AS codice FROM soci;
```

# Esercizio
Lo script deve registrare le visite alle pagine: ogni `INSERT` aumenta il contatore se la pagina esiste già. Alla fine la query mostra `pagina` (in maiuscolo) e `visite`. Ci sono dei bug: correggili.

# Dati
```sql
CREATE TABLE visite (pagina TEXT PRIMARY KEY, visite INTEGER NOT NULL);
```

# Codice
```sql
INSERT INTO visite VALUES ('home', 1) ON CONFLICT(pagina) DO UPDATE SET visite = 1;
INSERT INTO visite VALUES ('shop', 1) ON CONFLICT(pagina) DO UPDATE SET visite = 1;
INSERT INTO visite VALUES ('home', 1) ON CONFLICT(pagina) DO UPDATE SET visite = 1;
INSERT INTO visite VALUES ('home', 1) ON CONFLICT(pagina) DO UPDATE SET visite = 1;
SELECT LOWER(pagina) AS pagina, visite FROM visite ORDER BY visite DESC;
```

# Test
```sql
-- home visitata 3 volte
SELECT visite = 3 FROM risultato WHERE pagina = 'HOME';
-- shop visitata 1 volta
SELECT visite = 1 FROM risultato WHERE pagina = 'SHOP';
-- prima la più visitata
SELECT pagina = 'HOME' FROM risultato LIMIT 1;
```

# Suggerimenti
1. In caso di conflitto il contatore va **aumentato**: `SET visite = visite + excluded.visite` (oppure `visite + 1`).
2. La pagina va mostrata in maiuscolo: `UPPER`, non `LOWER`.

# Soluzione
```sql
INSERT INTO visite VALUES ('home', 1) ON CONFLICT(pagina) DO UPDATE SET visite = visite + excluded.visite;
INSERT INTO visite VALUES ('shop', 1) ON CONFLICT(pagina) DO UPDATE SET visite = visite + excluded.visite;
INSERT INTO visite VALUES ('home', 1) ON CONFLICT(pagina) DO UPDATE SET visite = visite + excluded.visite;
INSERT INTO visite VALUES ('home', 1) ON CONFLICT(pagina) DO UPDATE SET visite = visite + excluded.visite;
SELECT UPPER(pagina) AS pagina, visite FROM visite ORDER BY visite DESC;
```
