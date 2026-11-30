---
title: Unire tabelle con JOIN
type: order
xp: 30
---

# Spiegazione
I dati spesso sono divisi in più tabelle collegate da un **identificativo**. Con `JOIN` le unisci:

```sql
SELECT eroi.nome, armi.nome
FROM eroi
JOIN armi ON armi.eroe_id = eroi.id;
```

- `ON` dice come collegare le righe
- se due tabelle hanno colonne con lo stesso nome, scrivi `tabella.colonna`
- puoi dare un soprannome alle tabelle: `FROM eroi AS e`

# Esempio
```sql
SELECT e.nome, a.nome AS arma
FROM eroi AS e
JOIN armi AS a ON a.eroe_id = e.id
WHERE a.danno > 5;
```

# Esercizio
Riordina le righe della query che mostra, per ogni arma con **danno almeno 8**, il nome dell'eroe (`eroe`) e il nome dell'arma (`arma`), ordinate per danno decrescente.

# Dati
```sql
CREATE TABLE eroi (id INTEGER PRIMARY KEY, nome TEXT);
CREATE TABLE armi (id INTEGER PRIMARY KEY, nome TEXT, danno INTEGER, eroe_id INTEGER);
INSERT INTO eroi VALUES (1, 'Ada'), (2, 'Brando'), (3, 'Cleo');
INSERT INTO armi VALUES (1, 'Bacchetta', 6, 1), (2, 'Ascia', 9, 2), (3, 'Pugnale', 8, 3), (4, 'Spadone', 12, 2);
```

# Codice
```sql
SELECT e.nome AS eroe, a.nome AS arma
FROM armi AS a
JOIN eroi AS e ON e.id = a.eroe_id
WHERE a.danno >= 8
ORDER BY a.danno DESC;
```

# Test
```sql
-- tre armi
SELECT COUNT(*) = 3 FROM risultato;
-- colonne eroe e arma
SELECT group_concat(name, ',') = 'eroe,arma' FROM pragma_table_info('risultato');
-- ordine per danno
SELECT group_concat(arma, ',') = 'Spadone,Ascia,Pugnale' FROM risultato;
-- Brando ha lo Spadone
SELECT eroe = 'Brando' FROM risultato WHERE arma = 'Spadone';
```

# Suggerimenti
1. L'ordine delle parti è: SELECT, FROM, JOIN … ON, WHERE, ORDER BY.
2. Il punto e virgola sta alla fine dell'ultima riga.

# Soluzione
```sql
SELECT e.nome AS eroe, a.nome AS arma
FROM armi AS a
JOIN eroi AS e ON e.id = a.eroe_id
WHERE a.danno >= 8
ORDER BY a.danno DESC;
```
