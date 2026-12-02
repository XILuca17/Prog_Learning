---
title: "Inserire o aggiornare: UPSERT"
type: code
xp: 25
---

# Spiegazione
Se inserisci una riga con una chiave che **esiste già** ottieni un errore. Con `ON CONFLICT … DO UPDATE` (detto UPSERT) la riga esistente viene **aggiornata** invece:

```sql
INSERT INTO scorte VALUES ('frecce', 10)
ON CONFLICT(articolo) DO UPDATE SET quantita = quantita + excluded.quantita;
```

`excluded` è la riga che volevi inserire.

# Esempio
```sql
INSERT INTO scorte VALUES ('corde', 5) ON CONFLICT(articolo) DO UPDATE SET quantita = excluded.quantita;
```

# Esercizio
Arrivano **5 pozioni** e **2 mappe**: con un UPSERT aggiungi le quantità a quelle esistenti (o crea l'articolo se manca).

# Dati
```sql
CREATE TABLE scorte (articolo TEXT PRIMARY KEY, quantita INTEGER);
INSERT INTO scorte VALUES ('frecce', 20), ('pozioni', 3);
```

# Codice
```sql
-- scrivi qui la tua query

```

# Test
```sql
-- pozioni 8
SELECT quantita = 8 FROM scorte WHERE articolo = 'pozioni';
-- mappe 2
SELECT quantita = 2 FROM scorte WHERE articolo = 'mappe';
-- frecce invariate
SELECT quantita = 20 FROM scorte WHERE articolo = 'frecce';
```

# Suggerimenti
1. `INSERT INTO scorte VALUES ('pozioni', 5), ('mappe', 2)`
2. `ON CONFLICT(articolo) DO UPDATE SET quantita = quantita + excluded.quantita;`

# Soluzione
```sql
INSERT INTO scorte VALUES ('pozioni', 5), ('mappe', 2) ON CONFLICT(articolo) DO UPDATE SET quantita = quantita + excluded.quantita;
```
