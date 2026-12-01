---
title: "Boss: le statistiche del torneo"
type: boss
xp: 120
---

# Spiegazione
Il Contabile delle Arene custodisce i risultati del torneo e li rilascia solo a chi sa interrogarli: **LEFT JOIN, NULL, CASE, sottoquery e aggregazioni**.

Per conservare le tue query userai le **viste**: una vista è una query salvata con un nome, che poi si interroga come una tabella.

```sql
CREATE VIEW costosi AS SELECT titolo FROM giochi WHERE prezzo > 20;
SELECT * FROM costosi;
```

# Esempio
```sql
CREATE VIEW senza_vittorie AS
SELECT nome FROM squadre WHERE id NOT IN (SELECT squadra_id FROM vittorie);
```

# Esercizio
Ogni fase ti chiede di creare una **vista**. Le viste delle fasi precedenti restano nel codice: alla fine avrai tutte e tre.

# Dati
```sql
CREATE TABLE squadre (id INTEGER PRIMARY KEY, nome TEXT, citta TEXT);
CREATE TABLE partite (id INTEGER PRIMARY KEY, casa INTEGER, ospite INTEGER, gol_casa INTEGER, gol_ospite INTEGER);
INSERT INTO squadre VALUES (1, 'Draghi', 'Roma'), (2, 'Grifoni', 'Milano'), (3, 'Folletti', 'Napoli'), (4, 'Golem', NULL);
INSERT INTO partite VALUES (1, 1, 2, 3, 1), (2, 2, 3, 2, 2), (3, 3, 1, 0, 1), (4, 1, 3, NULL, NULL);
```

# Codice
```sql
-- crea qui le tue viste

```

# Fase 1
Crea la vista `mai_in_casa` con la colonna `nome` delle squadre che **non hanno mai giocato in casa**. Usa un `LEFT JOIN` o una sottoquery.

# Test 1
```sql
-- la vista esiste e contiene solo il Golem
SELECT group_concat(nome, ',') = 'Golem' FROM mai_in_casa;
```

# Fase 2
Crea la vista `esiti` con `id` ed `esito` di ogni partita **giocata** (gol non NULL): `'casa'` se ha vinto la squadra di casa, `'ospite'` se ha vinto l'ospite, `'pareggio'` altrimenti.

# Test 2
```sql
-- tre partite giocate
SELECT COUNT(*) = 3 FROM esiti;
-- esiti giusti
SELECT group_concat(esito, ',') = 'casa,pareggio,ospite' FROM (SELECT esito FROM esiti ORDER BY id);
```

# Fase 3
Crea la vista `classifica` con `nome` e `punti` di **tutte** le squadre: 3 per vittoria, 1 per pareggio, 0 per sconfitta, contando le partite in casa e in trasferta (quelle non giocate non contano).

# Test 3
```sql
-- tutte e 4 le squadre
SELECT COUNT(*) = 4 FROM classifica;
-- punti corretti
SELECT group_concat(nome || ':' || punti, ',') = 'Draghi:6,Folletti:1,Grifoni:1,Golem:0' FROM (SELECT * FROM classifica ORDER BY punti DESC, nome);
```

# Suggerimenti
1. Fase 1: `CREATE VIEW mai_in_casa AS SELECT s.nome FROM squadre s LEFT JOIN partite p ON p.casa = s.id WHERE p.id IS NULL;`
2. Fase 2: `WHERE gol_casa IS NOT NULL` e un `CASE WHEN gol_casa > gol_ospite THEN 'casa' WHEN ... END AS esito`.
3. Fase 3: una sottoquery con `UNION ALL` che dia, per ogni partita giocata, due righe `(squadra, punti)` (casa e ospite), poi `LEFT JOIN` dalle squadre, `GROUP BY` e `COALESCE(SUM(punti), 0)`.

# Soluzione
```sql
CREATE VIEW mai_in_casa AS
SELECT s.nome
FROM squadre AS s
LEFT JOIN partite AS p ON p.casa = s.id
WHERE p.id IS NULL;

CREATE VIEW esiti AS
SELECT id,
  CASE
    WHEN gol_casa > gol_ospite THEN 'casa'
    WHEN gol_casa < gol_ospite THEN 'ospite'
    ELSE 'pareggio'
  END AS esito
FROM partite
WHERE gol_casa IS NOT NULL;

CREATE VIEW classifica AS
SELECT s.nome, COALESCE(SUM(r.punti), 0) AS punti
FROM squadre AS s
LEFT JOIN (
  SELECT casa AS squadra,
    CASE WHEN gol_casa > gol_ospite THEN 3 WHEN gol_casa = gol_ospite THEN 1 ELSE 0 END AS punti
  FROM partite WHERE gol_casa IS NOT NULL
  UNION ALL
  SELECT ospite AS squadra,
    CASE WHEN gol_ospite > gol_casa THEN 3 WHEN gol_casa = gol_ospite THEN 1 ELSE 0 END AS punti
  FROM partite WHERE gol_casa IS NOT NULL
) AS r ON r.squadra = s.id
GROUP BY s.id;
```
