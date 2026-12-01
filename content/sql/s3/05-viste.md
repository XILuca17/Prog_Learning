---
title: Viste
type: order
xp: 30
---

# Spiegazione
Una **vista** è una query salvata con un nome, che si usa come una tabella:

```sql
CREATE VIEW top_giochi AS
SELECT titolo, voto FROM giochi WHERE voto >= 8;

SELECT * FROM top_giochi ORDER BY voto DESC;
```

Le viste non contengono dati propri: ogni volta che le interroghi rieseguono la query, quindi sono sempre aggiornate. Servono a:

- nascondere query complicate dietro un nome semplice
- mostrare solo alcune colonne (per esempio senza dati personali)
- riusare la stessa logica in tanti posti

`DROP VIEW top_giochi;` elimina la vista (i dati della tabella restano).

# Esempio
```sql
CREATE VIEW pubblici AS SELECT nickname, punti FROM utenti;   -- senza email e password
```

# Esercizio
Riordina le righe: crea la vista `riepilogo` con, per ogni classe, il numero di eroi (`quanti`) e il livello medio arrotondato (`media`), poi interrogala ordinando per `quanti` decrescente.

# Dati
```sql
CREATE TABLE eroi (nome TEXT, classe TEXT, livello INTEGER);
INSERT INTO eroi VALUES ('Ada', 'maga', 12), ('Bob', 'guerriero', 8), ('Cid', 'maga', 7), ('Dea', 'maga', 14);
```

# Codice
```sql
CREATE VIEW riepilogo AS
SELECT classe, COUNT(*) AS quanti, ROUND(AVG(livello)) AS media
FROM eroi
GROUP BY classe;
SELECT * FROM riepilogo
ORDER BY quanti DESC;
```

# Test
```sql
-- la vista esiste
SELECT COUNT(*) = 1 FROM sqlite_master WHERE type = 'view' AND name = 'riepilogo';
-- maghe: 3 con media 11
SELECT quanti = 3 AND media = 11 FROM riepilogo WHERE classe = 'maga';
-- la query finale parte dalle maghe
SELECT classe = 'maga' FROM risultato LIMIT 1;
```

# Suggerimenti
1. La vista si crea con `CREATE VIEW ... AS` seguito dalla sua query (SELECT, FROM, GROUP BY).
2. Il punto e virgola chiude la vista; dopo viene la query che la usa.

# Soluzione
```sql
CREATE VIEW riepilogo AS
SELECT classe, COUNT(*) AS quanti, ROUND(AVG(livello)) AS media
FROM eroi
GROUP BY classe;
SELECT * FROM riepilogo
ORDER BY quanti DESC;
```
