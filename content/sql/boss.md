---
title: "Boss: il registro della taverna"
type: boss
xp: 100
---

# Spiegazione
Il taverniere ha un database disordinato e ti chiede aiuto. Dovrai **creare**, **modificare** e **interrogare** i dati: `INSERT`, `UPDATE`, `DELETE` e una query finale con `JOIN`, `GROUP BY` e `ORDER BY`.

- `INSERT INTO tabella (col1, col2) VALUES (v1, v2);` aggiunge una riga
- `UPDATE tabella SET col = valore WHERE condizione;` modifica
- `DELETE FROM tabella WHERE condizione;` cancella (attenzione al WHERE!)
- `HAVING` filtra **dopo** il `GROUP BY`

# Esempio
```sql
UPDATE ordini SET quantita = quantita + 1 WHERE id = 3;
SELECT cliente_id, COUNT(*) FROM ordini GROUP BY cliente_id HAVING COUNT(*) > 1;
```

# Esercizio
Scrivi, in quest'ordine:

1. un `INSERT` che aggiunga il cliente **Zelda** con id **4**
2. un `INSERT` che aggiunga un ordine (id **7**) di Zelda per **2** pozioni (prodotto id **1**)
3. un `UPDATE` che porti a **3** il prezzo del prodotto **Pane**
4. un `DELETE` che cancelli gli ordini con quantità **0**
5. una `SELECT` finale con le colonne `cliente` e `spesa`: quanto ha speso ogni cliente (somma di prezzo × quantità), **solo** per chi ha speso **almeno 10**, dal più spendaccione

# Dati
```sql
CREATE TABLE clienti (id INTEGER PRIMARY KEY, nome TEXT);
CREATE TABLE prodotti (id INTEGER PRIMARY KEY, nome TEXT, prezzo INTEGER);
CREATE TABLE ordini (id INTEGER PRIMARY KEY, cliente_id INTEGER, prodotto_id INTEGER, quantita INTEGER);
INSERT INTO clienti VALUES (1, 'Link'), (2, 'Mira'), (3, 'Otto');
INSERT INTO prodotti VALUES (1, 'Pozione', 5), (2, 'Pane', 2), (3, 'Mappa', 12);
INSERT INTO ordini VALUES (1, 1, 1, 2), (2, 1, 2, 3), (3, 2, 3, 1), (4, 3, 2, 1), (5, 2, 1, 0), (6, 3, 1, 1);
```

# Codice
```sql
-- 1. nuovo cliente

-- 2. nuovo ordine

-- 3. aggiorna il prezzo del pane

-- 4. cancella gli ordini vuoti

-- 5. classifica della spesa

```

# Fase 1
Scrivi i due `INSERT`: il cliente Zelda (id 4) e il suo ordine (id 7, 2 pozioni).

# Test 1
```sql
-- Zelda è tra i clienti
SELECT COUNT(*) = 1 FROM clienti WHERE id = 4 AND nome = 'Zelda';
-- l'ordine di Zelda esiste
SELECT COUNT(*) = 1 FROM ordini WHERE id = 7 AND cliente_id = 4 AND prodotto_id = 1 AND quantita = 2;
```

# Fase 2
Aggiungi l'`UPDATE` del prezzo del pane e il `DELETE` degli ordini vuoti.

# Test 2
```sql
-- il pane costa 3
SELECT prezzo = 3 FROM prodotti WHERE nome = 'Pane';
-- niente ordini vuoti
SELECT COUNT(*) = 0 FROM ordini WHERE quantita = 0;
-- ordini rimasti: 6
SELECT COUNT(*) = 6 FROM ordini;
```

# Fase 3
Scrivi la `SELECT` finale con la classifica della spesa (almeno 10, dal più spendaccione).

# Test 3
```sql
-- colonne cliente e spesa
SELECT group_concat(name, ',') = 'cliente,spesa' FROM pragma_table_info('risultato');
-- classifica: Link 19, Mira 12, Zelda 10
SELECT group_concat(cliente || ':' || spesa, ',') = 'Link:19,Mira:12,Zelda:10' FROM risultato;
```

# Suggerimenti
1. `INSERT INTO clienti (id, nome) VALUES (4, 'Zelda');` e simile per `ordini` (4 colonne).
2. `UPDATE prodotti SET prezzo = 3 WHERE nome = 'Pane';` e `DELETE FROM ordini WHERE quantita = 0;`
3. Nella SELECT unisci le tre tabelle con due `JOIN`, poi `GROUP BY c.nome`, `HAVING SUM(p.prezzo * o.quantita) >= 10` e `ORDER BY spesa DESC`.

# Soluzione
```sql
INSERT INTO clienti (id, nome) VALUES (4, 'Zelda');
INSERT INTO ordini (id, cliente_id, prodotto_id, quantita) VALUES (7, 4, 1, 2);
UPDATE prodotti SET prezzo = 3 WHERE nome = 'Pane';
DELETE FROM ordini WHERE quantita = 0;
SELECT c.nome AS cliente, SUM(p.prezzo * o.quantita) AS spesa
FROM ordini AS o
JOIN clienti AS c ON c.id = o.cliente_id
JOIN prodotti AS p ON p.id = o.prodotto_id
GROUP BY c.nome
HAVING SUM(p.prezzo * o.quantita) >= 10
ORDER BY spesa DESC;
```
