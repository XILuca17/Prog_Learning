---
title: Contare e raggruppare
type: predict
xp: 25
---

# Spiegazione
Le **funzioni di aggregazione** riassumono tante righe in un solo valore:

- `COUNT(*)` conta le righe
- `SUM(col)` somma, `AVG(col)` media
- `MIN(col)` e `MAX(col)`

Con `GROUP BY` il calcolo viene fatto **per gruppo**:

```sql
SELECT classe, COUNT(*) FROM eroi GROUP BY classe;
```

`AS` dà un nome a una colonna calcolata: `SUM(oro) AS totale`.

# Esempio
```sql
SELECT COUNT(*) AS quanti, MAX(livello) AS massimo FROM eroi;
```

# Esercizio
Guarda i dati e prevedi la tabella restituita dalla query. Compilala nell'editor qui sotto: nella prima riga i **nomi delle colonne** (con `AS` la colonna prende il nome dell'alias), poi una riga per ogni risultato. Puoi aggiungere o togliere righe e colonne; maiuscole e spazi non contano.

# Dati
```sql
CREATE TABLE eroi (nome TEXT, classe TEXT, oro INTEGER);
INSERT INTO eroi VALUES ('Ada', 'maga', 300), ('Elsa', 'maga', 200), ('Brando', 'guerriero', 100);
```

# Codice
```sql
SELECT classe, SUM(oro) AS totale
FROM eroi
GROUP BY classe
ORDER BY totale DESC;
```

# Suggerimenti
1. Ci sono due gruppi: `maga` e `guerriero`.
2. Le maghe hanno 300 + 200 = 500 d'oro; il gruppo con più oro viene per primo.

# Soluzione
```
+-----------+--------+
| classe    | totale |
+-----------+--------+
| maga      | 500    |
| guerriero | 100    |
+-----------+--------+
(2 righe)
```
