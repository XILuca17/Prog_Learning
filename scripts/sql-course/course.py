# Curriculum del mondo SQL: UN concetto per livello, esercizi che si superano solo usando quel concetto.
# Ogni voce: id, title, type, data, expl, ex (esempio), task, sol, cols, ordered, hints
#   type: code | predict | bug (con 'start') | boss (con 'phases')
#   tests personalizzati: 'tests' = [(nome, query che restituisce 1)] (per INSERT/UPDATE/CREATE…)
from datasets import EROI, GIOCHI, NEGOZIO, DIPENDENTI

S = []  # sezioni


def section(title, desc, folder, levels, boss):
    S.append(dict(title=title, desc=desc, folder=folder, levels=levels, boss=boss))


# ---------------------------------------------------------------- 1
section('Primi passi', 'tabelle, SELECT, colonne, alias, calcoli, DISTINCT, LIMIT', 's1', [
 dict(id='01-tabelle', title='Cos\'è una tabella', type='code', data=EROI,
  expl="""Un **database** contiene delle **tabelle**. Una tabella è come un foglio di calcolo:
- ogni **colonna** ha un nome (`nome`, `classe`, `oro`…)
- ogni **riga** è un elemento (un eroe)

Per *leggere* una tabella si usa `SELECT`. L'asterisco `*` vuol dire "tutte le colonne":

```sql
SELECT * FROM eroi;
```

Si legge: "seleziona tutte le colonne dalla tabella eroi". Il punto e virgola chiude l'istruzione.""",
  ex="SELECT * FROM eroi;",
  task="Mostra **tutta** la tabella `eroi` (tutte le righe e tutte le colonne). Premi **Esegui** per vedere il risultato.",
  sol="SELECT * FROM eroi;", cols=['id', 'nome', 'classe', 'livello', 'oro', 'citta'], ordered=False,
  hints=['Serve una sola istruzione: `SELECT` … `FROM` …', '`*` significa "tutte le colonne": `SELECT * FROM eroi;`']),
 dict(id='02-colonne', title='Scegliere le colonne', type='code', data=EROI,
  expl="""Spesso non servono tutte le colonne. Al posto di `*` si scrive l'**elenco delle colonne**, separate da virgole:

```sql
SELECT nome, livello FROM eroi;
```

Le colonne compaiono nel risultato **nell'ordine in cui le scrivi**.""",
  ex="SELECT classe, nome FROM eroi;",
  task="Mostra solo le colonne `nome` e `oro` (in quest'ordine) di tutti gli eroi.",
  sol="SELECT nome, oro FROM eroi;", cols=['nome', 'oro'], ordered=False,
  hints=['Scrivi i nomi delle colonne dopo `SELECT`, separati da una virgola.', '`SELECT nome, oro FROM eroi;`']),
 dict(id='03-alias', title='Rinominare con AS', type='code', data=EROI,
  expl="""Con `AS` dai un **nome nuovo** (alias) a una colonna del risultato. La tabella non cambia: cambia solo l'intestazione di quello che vedi.

```sql
SELECT nome AS eroe FROM eroi;
```

La colonna si chiamerà `eroe` invece di `nome`.""",
  ex="SELECT nome AS personaggio, citta AS luogo FROM eroi;",
  task="Mostra il nome degli eroi in una colonna chiamata `eroe` e la loro classe in una colonna chiamata `mestiere`.",
  sol="SELECT nome AS eroe, classe AS mestiere FROM eroi;", cols=['eroe', 'mestiere'], ordered=False,
  hints=['Dopo ogni colonna scrivi `AS` e il nuovo nome.', '`SELECT nome AS eroe, classe AS mestiere FROM eroi;`']),
 dict(id='04-calcoli', title='Fare calcoli', type='code', data=EROI,
  expl="""Nel `SELECT` puoi anche **calcolare** valori nuovi con `+ - * /`. Il calcolo viene fatto riga per riga:

```sql
SELECT nome, livello + 1 AS prossimo_livello FROM eroi;
```

Conviene sempre dare un nome al calcolo con `AS`.""",
  ex="SELECT nome, oro / 10 AS decimi FROM eroi;",
  task="Il re raddoppia l'oro di tutti! Mostra `nome` e, in una colonna chiamata `oro_doppio`, l'oro moltiplicato per 2.",
  sol="SELECT nome, oro * 2 AS oro_doppio FROM eroi;", cols=['nome', 'oro_doppio'], ordered=False,
  hints=['La moltiplicazione si scrive con `*`: `oro * 2`.', '`SELECT nome, oro * 2 AS oro_doppio FROM eroi;`']),
 dict(id='05-distinct', title='Togliere i doppioni con DISTINCT', type='code', data=EROI,
  expl="""Se una colonna contiene valori ripetuti, `DISTINCT` li mostra **una volta sola**:

```sql
SELECT DISTINCT citta FROM eroi;
```

Ci sono tre eroi guerrieri, ma `SELECT DISTINCT classe` mostra `guerriero` una volta.""",
  ex="SELECT DISTINCT citta FROM eroi;",
  task="Mostra l'elenco delle **classi** degli eroi, senza ripetizioni (una sola colonna `classe`).",
  sol="SELECT DISTINCT classe FROM eroi;", cols=['classe'], ordered=False,
  hints=['`DISTINCT` va subito dopo `SELECT`.', '`SELECT DISTINCT classe FROM eroi;`']),
 dict(id='06-limit', title='Poche righe con LIMIT', type='code', data=EROI,
  expl="""`LIMIT n` alla fine della query mostra **al massimo n righe**. È utile per dare un'occhiata a una tabella grande:

```sql
SELECT nome FROM eroi LIMIT 2;
```

Senza un ordinamento (lo vedrai presto) le righe arrivano nell'ordine in cui sono salvate.""",
  ex="SELECT * FROM eroi LIMIT 1;",
  task="Mostra `nome` e `classe` dei **primi 3** eroi della tabella.",
  sol="SELECT nome, classe FROM eroi LIMIT 3;", cols=['nome', 'classe'], ordered=True,
  hints=['`LIMIT` va alla fine, dopo `FROM eroi`.', '`SELECT nome, classe FROM eroi LIMIT 3;`']),
], dict(title='Boss: il censimento del villaggio', data=EROI,
  expl="Il Re del villaggio vuole tre rapporti. Ognuno va salvato come **vista**: una query con un nome, che si crea così:\n\n```sql\nCREATE VIEW nome_vista AS\nSELECT ...;\n```\n\nScrivi le tre viste una sotto l'altra: ogni vista è una \"vita\" del boss.",
  phases=[
   dict(view='rubrica', task='Crea la vista `rubrica` con le colonne `eroe` (il nome) e `luogo` (la città) di tutti gli eroi.',
        sol='SELECT nome AS eroe, citta AS luogo FROM eroi', cols=['eroe', 'luogo'], ordered=False,
        hints=['Usa `AS` per rinominare.', '`CREATE VIEW rubrica AS SELECT nome AS eroe, citta AS luogo FROM eroi;`']),
   dict(view='tasse', task='Crea la vista `tasse` con `nome` e `tassa`: un decimo dell\'oro (`oro / 10`).',
        sol='SELECT nome, oro / 10 AS tassa FROM eroi', cols=['nome', 'tassa'], ordered=False,
        hints=['Il calcolo è `oro / 10`.', '`CREATE VIEW tasse AS SELECT nome, oro / 10 AS tassa FROM eroi;`']),
   dict(view='mestieri', task='Crea la vista `mestieri` con l\'elenco delle classi **senza doppioni** (colonna `classe`).',
        sol='SELECT DISTINCT classe FROM eroi', cols=['classe'], ordered=False,
        hints=['Ti serve `DISTINCT`.', '`CREATE VIEW mestieri AS SELECT DISTINCT classe FROM eroi;`']),
  ]))

# ---------------------------------------------------------------- 2
section('Filtrare con WHERE', 'uguale, confronti, AND, OR, IN, BETWEEN, LIKE, NOT', 's2', [
 dict(id='01-where', title='WHERE: tenere solo alcune righe', type='code', data=EROI,
  expl="""`WHERE` filtra le righe: restano solo quelle per cui la **condizione** è vera.

```sql
SELECT nome FROM eroi WHERE classe = 'maga';
```

- il testo va **tra apici singoli**: `'maga'`
- i numeri si scrivono senza apici: `WHERE livello = 12`
- l'ordine è sempre: `SELECT … FROM … WHERE …`""",
  ex="SELECT nome, livello FROM eroi WHERE citta = 'Milano';",
  task="Mostra `nome` e `oro` dei soli eroi di classe `guerriero`.",
  sol="SELECT nome, oro FROM eroi WHERE classe = 'guerriero';", cols=['nome', 'oro'], ordered=False,
  hints=['La condizione è `classe = \'guerriero\'` (con gli apici).', '`SELECT nome, oro FROM eroi WHERE classe = \'guerriero\';`']),
 dict(id='02-confronti', title='Maggiore, minore, diverso', type='code', data=EROI,
  expl="""Oltre a `=` puoi confrontare con:

| Simbolo | Significa |
|---|---|
| `>` / `<` | maggiore / minore |
| `>=` / `<=` | maggiore o uguale / minore o uguale |
| `<>` (o `!=`) | diverso |

```sql
SELECT nome FROM eroi WHERE oro < 100;
```""",
  ex="SELECT nome FROM eroi WHERE classe <> 'maga';",
  task="Mostra il `nome` degli eroi con livello **almeno 10** (10 compreso).",
  sol="SELECT nome FROM eroi WHERE livello >= 10;", cols=['nome'], ordered=False,
  hints=['"Almeno 10" vuol dire 10 o di più.', '`WHERE livello >= 10`']),
 dict(id='03-and', title='Due condizioni insieme: AND', type='code', data=EROI,
  expl="""Con `AND` una riga resta solo se **entrambe** le condizioni sono vere:

```sql
SELECT nome FROM eroi WHERE classe = 'maga' AND oro > 300;
```

Ada è maga e ha 340 d'oro → resta. Elsa è maga ma ha 210 → esclusa.""",
  ex="SELECT nome FROM eroi WHERE citta = 'Roma' AND livello > 12;",
  task="Mostra il `nome` dei **guerrieri** con livello **maggiore di 5**.",
  sol="SELECT nome FROM eroi WHERE classe = 'guerriero' AND livello > 5;", cols=['nome'], ordered=False,
  hints=['Le due condizioni sono `classe = \'guerriero\'` e `livello > 5`.', 'Uniscile con `AND`.']),
 dict(id='04-or', title='Una o l\'altra: OR', type='code', data=EROI,
  expl="""Con `OR` basta che **una** delle condizioni sia vera:

```sql
SELECT nome FROM eroi WHERE citta = 'Roma' OR citta = 'Torino';
```

Se mescoli `AND` e `OR`, usa le **parentesi** per dire cosa va insieme:

```sql
WHERE (classe = 'maga' OR classe = 'ladra') AND oro > 300
```""",
  ex="SELECT nome FROM eroi WHERE livello < 5 OR livello > 12;",
  task="Mostra `nome` e `classe` degli eroi che sono **maghe oppure ladre** e hanno **più di 300** d'oro.",
  sol="SELECT nome, classe FROM eroi WHERE (classe = 'maga' OR classe = 'ladra') AND oro > 300;", cols=['nome', 'classe'], ordered=False,
  hints=['Senza parentesi l\'`AND` viene valutato prima dell\'`OR`.', '`WHERE (classe = \'maga\' OR classe = \'ladra\') AND oro > 300`']),
 dict(id='05-in', title='Una lista di valori: IN', type='code', data=EROI,
  expl="""`IN (…)` è una scorciatoia per tanti `OR` sulla stessa colonna:

```sql
SELECT nome FROM eroi WHERE citta IN ('Roma', 'Napoli');
```

equivale a `citta = 'Roma' OR citta = 'Napoli'`.""",
  ex="SELECT nome FROM eroi WHERE livello IN (3, 5, 7);",
  task="Mostra il `nome` degli eroi che vivono a `Milano`, `Napoli` o `Torino`, usando `IN`.",
  sol="SELECT nome FROM eroi WHERE citta IN ('Milano', 'Napoli', 'Torino');", cols=['nome'], ordered=False,
  hints=['Scrivi le città tra parentesi, separate da virgole e tra apici.', '`WHERE citta IN (\'Milano\', \'Napoli\', \'Torino\')`']),
 dict(id='06-between', title='Un intervallo: BETWEEN', type='code', data=EROI,
  expl="""`BETWEEN a AND b` tiene i valori **da a fino a b, estremi compresi**:

```sql
SELECT nome FROM eroi WHERE livello BETWEEN 5 AND 10;
```

è come `livello >= 5 AND livello <= 10`.""",
  ex="SELECT nome FROM eroi WHERE oro BETWEEN 100 AND 300;",
  task="Mostra `nome` e `oro` degli eroi con oro **tra 200 e 450** (compresi), usando `BETWEEN`.",
  sol="SELECT nome, oro FROM eroi WHERE oro BETWEEN 200 AND 450;", cols=['nome', 'oro'], ordered=False,
  hints=['La forma è `colonna BETWEEN minimo AND massimo`.', '`WHERE oro BETWEEN 200 AND 450`']),
 dict(id='07-like', title='Cercare nel testo: LIKE', type='code', data=EROI,
  expl="""`LIKE` confronta un testo con un **modello**:
- `%` = qualsiasi sequenza di caratteri (anche nessuno)
- `_` = esattamente un carattere

```sql
WHERE nome LIKE 'A%'     -- inizia con A
WHERE nome LIKE '%o'     -- finisce con o
WHERE nome LIKE '%ri%'   -- contiene "ri"
```

In SQLite `LIKE` non distingue maiuscole e minuscole.""",
  ex="SELECT nome FROM eroi WHERE nome LIKE '%a';",
  task="Mostra il `nome` degli eroi il cui nome **finisce con la lettera o**.",
  sol="SELECT nome FROM eroi WHERE nome LIKE '%o';", cols=['nome'], ordered=False,
  hints=['"Finisce con o" → qualsiasi cosa prima, poi `o`.', '`WHERE nome LIKE \'%o\'`']),
 dict(id='08-not', title='Il contrario: NOT', type='code', data=EROI,
  expl="""`NOT` rovescia una condizione:

```sql
WHERE classe NOT IN ('maga', 'ladra')
WHERE nome NOT LIKE 'A%'
WHERE NOT (oro > 100)
```""",
  ex="SELECT nome FROM eroi WHERE nome NOT LIKE '%a';",
  task="Mostra `nome` e `classe` degli eroi che **non** sono né guerrieri né maghe (usa `NOT IN`).",
  sol="SELECT nome, classe FROM eroi WHERE classe NOT IN ('guerriero', 'maga');", cols=['nome', 'classe'], ordered=False,
  hints=['`NOT IN` funziona come `IN`, ma tiene tutto il resto.', '`WHERE classe NOT IN (\'guerriero\', \'maga\')`']),
], dict(title='Boss: la bacheca delle missioni', data=EROI,
  expl="Per sconfiggere il boss crea tre viste (`CREATE VIEW nome AS SELECT …;`) con i filtri giusti.",
  phases=[
   dict(view='ricchi_di_roma', task='Vista `ricchi_di_roma`: `nome` e `oro` degli eroi di **Roma** con **più di 300** d\'oro.',
        sol="SELECT nome, oro FROM eroi WHERE citta = 'Roma' AND oro > 300", cols=['nome', 'oro'], ordered=False,
        hints=['Due condizioni unite da `AND`.', "`WHERE citta = 'Roma' AND oro > 300`"]),
   dict(view='reclute', task='Vista `reclute`: il `nome` degli eroi con livello **da 3 a 8** compresi, ma **non** guerrieri.',
        sol="SELECT nome FROM eroi WHERE livello BETWEEN 3 AND 8 AND classe <> 'guerriero'", cols=['nome'], ordered=False,
        hints=['Usa `BETWEEN` per il livello.', "`WHERE livello BETWEEN 3 AND 8 AND classe <> 'guerriero'`"]),
   dict(view='nomi_con_a', task='Vista `nomi_con_a`: `nome` e `citta` degli eroi il cui nome **contiene** la lettera `a` e che vivono a `Roma` o `Torino`.',
        sol="SELECT nome, citta FROM eroi WHERE nome LIKE '%a%' AND citta IN ('Roma', 'Torino')", cols=['nome', 'citta'], ordered=False,
        hints=['"Contiene a" → `LIKE \'%a%\'`.', "Aggiungi `AND citta IN ('Roma', 'Torino')`"]),
  ]))

# ---------------------------------------------------------------- 3
section('Ordinare e valori mancanti', 'ORDER BY, DESC, più colonne, top N, NULL, COALESCE', 's3', [
 dict(id='01-order', title='Ordinare con ORDER BY', type='code', data=EROI,
  expl="""`ORDER BY colonna` ordina il risultato **dal più piccolo al più grande** (o in ordine alfabetico per il testo):

```sql
SELECT nome, livello FROM eroi ORDER BY livello;
```

`ORDER BY` va dopo `WHERE` (se c'è).""",
  ex="SELECT nome FROM eroi ORDER BY nome;",
  task="Mostra `nome` e `oro` di tutti gli eroi, dal **meno** ricco al **più** ricco.",
  sol="SELECT nome, oro FROM eroi ORDER BY oro;", cols=['nome', 'oro'], ordered=True,
  hints=['Dal più piccolo al più grande è l\'ordine normale.', '`ORDER BY oro`']),
 dict(id='02-desc', title='Ordine decrescente: DESC', type='code', data=EROI,
  expl="""Aggiungendo `DESC` l'ordine si rovescia: **dal più grande al più piccolo** (o dalla Z alla A).

```sql
SELECT nome, livello FROM eroi ORDER BY livello DESC;
```

L'ordine normale si chiama `ASC` (si può omettere).""",
  ex="SELECT nome FROM eroi ORDER BY nome DESC;",
  task="Mostra `nome` e `livello` degli eroi di **Roma**, dal livello **più alto** al più basso.",
  sol="SELECT nome, livello FROM eroi WHERE citta = 'Roma' ORDER BY livello DESC;", cols=['nome', 'livello'], ordered=True,
  hints=['Prima il filtro `WHERE`, poi `ORDER BY`.', '`ORDER BY livello DESC`']),
 dict(id='03-piu-colonne', title='Ordinare su più colonne', type='code', data=EROI,
  expl="""Se due righe hanno lo stesso valore, puoi dire come ordinarle con una **seconda colonna**:

```sql
SELECT classe, nome FROM eroi ORDER BY classe, nome;
```

Prima per classe; a parità di classe, per nome. Ogni colonna può avere il suo `DESC`: `ORDER BY livello DESC, nome`.""",
  ex="SELECT citta, nome FROM eroi ORDER BY citta, nome;",
  task="Mostra `nome` e `livello` di tutti gli eroi, dal livello più **alto**; a **parità di livello**, in ordine **alfabetico** di nome.",
  sol="SELECT nome, livello FROM eroi ORDER BY livello DESC, nome;", cols=['nome', 'livello'], ordered=True,
  hints=['Ada e Ivo hanno entrambi livello 12: chi viene prima?', '`ORDER BY livello DESC, nome`']),
 dict(id='04-top', title='La classifica: ORDER BY + LIMIT', type='code', data=EROI,
  expl="""Unendo `ORDER BY` e `LIMIT` ottieni i **primi N** di una classifica:

```sql
SELECT nome, livello FROM eroi ORDER BY livello DESC LIMIT 3;
```

Prima si ordina, poi si tagliano le prime righe.""",
  ex="SELECT nome FROM eroi ORDER BY oro LIMIT 1;",
  task="Mostra `nome` e `oro` dei **2 eroi più ricchi**.",
  sol="SELECT nome, oro FROM eroi ORDER BY oro DESC LIMIT 2;", cols=['nome', 'oro'], ordered=True,
  hints=['Ordina dal più ricco, poi prendi solo 2 righe.', '`ORDER BY oro DESC LIMIT 2`']),
 dict(id='05-null', title='Il valore mancante: NULL', type='code', data=EROI,
  expl="""Quando un dato **manca** la cella contiene `NULL` ("niente"). Elsa e Ivo non hanno una città.

Attenzione: `NULL` non si confronta con `=`! Si usa:

```sql
WHERE citta IS NULL       -- manca
WHERE citta IS NOT NULL   -- c'è
```

`citta = NULL` non è mai vero: restituisce zero righe.""",
  ex="SELECT nome FROM eroi WHERE citta IS NOT NULL;",
  task="Mostra il `nome` degli eroi **senza città**.",
  sol="SELECT nome FROM eroi WHERE citta IS NULL;", cols=['nome'], ordered=False,
  hints=['Non usare `=` con NULL.', '`WHERE citta IS NULL`']),
 dict(id='06-coalesce', title='Sostituire i NULL: COALESCE', type='code', data=EROI,
  expl="""`COALESCE(a, b)` restituisce `a`, ma se `a` è `NULL` restituisce `b`. Serve per mostrare un valore "di riserva":

```sql
SELECT nome, COALESCE(citta, 'sconosciuta') AS citta FROM eroi;
```""",
  ex="SELECT nome, COALESCE(citta, '?') AS dove FROM eroi;",
  task="Mostra `nome` e una colonna `casa` con la città dell'eroe, o la parola `nomade` se la città manca.",
  sol="SELECT nome, COALESCE(citta, 'nomade') AS casa FROM eroi;", cols=['nome', 'casa'], ordered=False,
  hints=['`COALESCE(citta, \'nomade\')`', 'Non dimenticare `AS casa`.']),
], dict(title='Boss: la classifica della gilda', data=GIOCHI,
  expl="Il boss custodisce l'archivio dei giochi. Crea tre viste (`CREATE VIEW nome AS SELECT …;`). Attenzione: alcuni giochi non hanno voto (`NULL`).",
  phases=[
   dict(view='piu_recenti', task='Vista `piu_recenti`: `titolo` e `anno` dei **3 giochi più recenti** (dal più nuovo).',
        sol='SELECT titolo, anno FROM giochi ORDER BY anno DESC LIMIT 3', cols=['titolo', 'anno'], ordered=True,
        hints=['Ordina per anno decrescente e limita.', '`ORDER BY anno DESC LIMIT 3`']),
   dict(view='senza_voto', task='Vista `senza_voto`: il `titolo` dei giochi senza voto, in ordine alfabetico.',
        sol='SELECT titolo FROM giochi WHERE voto IS NULL ORDER BY titolo', cols=['titolo'], ordered=True,
        hints=['`IS NULL`, non `= NULL`.', '`WHERE voto IS NULL ORDER BY titolo`']),
   dict(view='catalogo', task='Vista `catalogo`: `titolo`, `prezzo` e `voto` (con **0** al posto dei voti mancanti), ordinati per prezzo **crescente** e a parità per titolo.',
        sol='SELECT titolo, prezzo, COALESCE(voto, 0) AS voto FROM giochi ORDER BY prezzo, titolo', cols=['titolo', 'prezzo', 'voto'], ordered=True,
        hints=['`COALESCE(voto, 0) AS voto`', '`ORDER BY prezzo, titolo`']),
  ]))

# ---------------------------------------------------------------- 4
section('Contare e riassumere', 'COUNT, SUM, AVG, MIN, MAX, ROUND, GROUP BY, HAVING', 's4', [
 dict(id='01-count', title='Contare le righe: COUNT(*)', type='code', data=EROI,
  expl="""Le **funzioni di aggregazione** riassumono tante righe in **un solo valore**. La più semplice è `COUNT(*)`, che conta le righe:

```sql
SELECT COUNT(*) AS quanti FROM eroi;
```

Funziona anche con `WHERE`: conta solo le righe rimaste.""",
  ex="SELECT COUNT(*) AS romani FROM eroi WHERE citta = 'Roma';",
  task="Conta quanti eroi sono **guerrieri**: una sola colonna chiamata `guerrieri`.",
  sol="SELECT COUNT(*) AS guerrieri FROM eroi WHERE classe = 'guerriero';", cols=['guerrieri'], ordered=False,
  hints=['Prima filtra con `WHERE`, `COUNT(*)` conta ciò che resta.', '`SELECT COUNT(*) AS guerrieri FROM eroi WHERE classe = \'guerriero\';`']),
 dict(id='02-count-colonna', title='COUNT di una colonna', type='predict', data=EROI,
  expl="""`COUNT(*)` conta **tutte** le righe. `COUNT(colonna)` conta solo le righe in cui quella colonna **non è NULL**.

```sql
SELECT COUNT(*) AS righe, COUNT(citta) AS con_citta FROM eroi;
```

E `COUNT(DISTINCT colonna)` conta i valori **diversi**.""",
  ex="SELECT COUNT(DISTINCT classe) AS classi FROM eroi;",
  task="Guarda i dati e prevedi la tabella restituita dalla query. Compilala nell'editor (prima riga: nomi delle colonne).",
  code="SELECT COUNT(*) AS tutti, COUNT(citta) AS con_citta, COUNT(DISTINCT citta) AS citta_diverse FROM eroi;",
  hints=['Gli eroi sono 8; due non hanno città.', 'Le città diverse sono Roma, Milano, Napoli, Torino.']),
 dict(id='03-sum-avg', title='Somma e media: SUM e AVG', type='code', data=EROI,
  expl="""- `SUM(colonna)` → la **somma** dei valori
- `AVG(colonna)` → la **media** (average)

```sql
SELECT SUM(oro) AS tesoro FROM eroi;
SELECT AVG(livello) AS livello_medio FROM eroi;
```""",
  ex="SELECT SUM(oro) AS oro_maghe FROM eroi WHERE classe = 'maga';",
  task="Mostra, in una sola riga, la **somma** dell'oro (colonna `totale`) e la **media** dei livelli (colonna `media`) di tutti gli eroi.",
  sol="SELECT SUM(oro) AS totale, AVG(livello) AS media FROM eroi;", cols=['totale', 'media'], ordered=False,
  hints=['Puoi mettere più funzioni nello stesso `SELECT`, separate da virgole.', '`SELECT SUM(oro) AS totale, AVG(livello) AS media FROM eroi;`']),
 dict(id='04-min-max', title='Il più piccolo e il più grande: MIN e MAX', type='code', data=EROI,
  expl="""- `MIN(colonna)` → il valore più piccolo
- `MAX(colonna)` → il valore più grande

```sql
SELECT MIN(livello) AS minimo, MAX(livello) AS massimo FROM eroi;
```""",
  ex="SELECT MAX(oro) AS piu_ricco FROM eroi WHERE citta = 'Milano';",
  task="Mostra l'oro **minimo** (colonna `minimo`) e **massimo** (colonna `massimo`) tra i **guerrieri**.",
  sol="SELECT MIN(oro) AS minimo, MAX(oro) AS massimo FROM eroi WHERE classe = 'guerriero';", cols=['minimo', 'massimo'], ordered=False,
  hints=['Filtra i guerrieri con `WHERE`.', '`SELECT MIN(oro) AS minimo, MAX(oro) AS massimo FROM eroi WHERE …`']),
 dict(id='05-round', title='Arrotondare: ROUND', type='code', data=GIOCHI,
  expl="""Le medie hanno spesso tanti decimali. `ROUND(valore, cifre)` arrotonda:

```sql
SELECT ROUND(AVG(prezzo), 2) AS prezzo_medio FROM giochi;
```

`ROUND(x)` senza cifre arrotonda all'intero (con un `.0` finale).""",
  ex="SELECT ROUND(19.987, 1) AS arrotondato;",
  task="Mostra il **prezzo medio** dei giochi arrotondato a **1 decimale**, in una colonna `media`.",
  sol="SELECT ROUND(AVG(prezzo), 1) AS media FROM giochi;", cols=['media'], ordered=False,
  hints=['Prima calcoli la media, poi la arrotondi: `ROUND(AVG(...), 1)`.', '`SELECT ROUND(AVG(prezzo), 1) AS media FROM giochi;`']),
 dict(id='06-group-by', title='Un riassunto per gruppo: GROUP BY', type='code', data=EROI,
  expl="""`GROUP BY colonna` divide le righe in **gruppi** con lo stesso valore, e le funzioni di aggregazione lavorano **su ogni gruppo**:

```sql
SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe;
```

Risultato: una riga per ogni classe, con quanti eroi ha. Nel `SELECT` metti la colonna del gruppo e le funzioni di aggregazione.""",
  ex="SELECT citta, COUNT(*) AS abitanti FROM eroi GROUP BY citta;",
  task="Per ogni `classe`, mostra la **somma dell'oro** in una colonna `oro_totale`.",
  sol="SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe;", cols=['classe', 'oro_totale'], ordered=False,
  hints=['Il gruppo è la classe: `GROUP BY classe`.', '`SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe;`']),
 dict(id='07-group-order', title='Gruppi ordinati', type='code', data=EROI,
  expl="""Dopo `GROUP BY` puoi ordinare i gruppi con `ORDER BY`, anche usando l'**alias** di un aggregato:

```sql
SELECT classe, COUNT(*) AS quanti
FROM eroi
GROUP BY classe
ORDER BY quanti DESC;
```

L'ordine delle parti è: `SELECT … FROM … WHERE … GROUP BY … ORDER BY … LIMIT …`""",
  ex="SELECT citta, MAX(livello) AS top FROM eroi GROUP BY citta ORDER BY top DESC;",
  task="Per ogni `classe`, mostra il **livello medio** (colonna `media`), dalla classe con media **più alta**; a parità di media, in ordine alfabetico di classe.",
  sol="SELECT classe, AVG(livello) AS media FROM eroi GROUP BY classe ORDER BY media DESC, classe;", cols=['classe', 'media'], ordered=True,
  hints=['`GROUP BY classe`, poi `ORDER BY media DESC, classe`.', 'Ladre e chierici hanno la stessa media: il secondo criterio decide chi viene prima.']),
 dict(id='08-having', title='Filtrare i gruppi: HAVING', type='code', data=EROI,
  expl="""`WHERE` filtra le **righe** prima di raggruppare. Per filtrare i **gruppi** dopo l'aggregazione si usa `HAVING`:

```sql
SELECT classe, COUNT(*) AS quanti
FROM eroi
GROUP BY classe
HAVING COUNT(*) >= 2;
```

Restano solo le classi con almeno 2 eroi.""",
  ex="SELECT citta, SUM(oro) AS tot FROM eroi GROUP BY citta HAVING SUM(oro) > 400;",
  task="Mostra le classi (`classe`) il cui oro **totale** (colonna `oro_totale`) supera **500**.",
  sol="SELECT classe, SUM(oro) AS oro_totale FROM eroi GROUP BY classe HAVING SUM(oro) > 500;", cols=['classe', 'oro_totale'], ordered=False,
  hints=['La condizione riguarda una somma: va in `HAVING`, non in `WHERE`.', '`GROUP BY classe HAVING SUM(oro) > 500`']),
], dict(title='Boss: il tesoriere del regno', data=GIOCHI,
  expl="Il tesoriere vuole tre riassunti sui giochi. Crea tre viste (`CREATE VIEW nome AS SELECT …;`).",
  phases=[
   dict(view='riepilogo', task='Vista `riepilogo`: una riga con `quanti` (numero di giochi), `votati` (quanti hanno un voto) e `piu_caro` (prezzo massimo).',
        sol='SELECT COUNT(*) AS quanti, COUNT(voto) AS votati, MAX(prezzo) AS piu_caro FROM giochi', cols=['quanti', 'votati', 'piu_caro'], ordered=False,
        hints=['`COUNT(voto)` non conta i NULL.', '`SELECT COUNT(*) AS quanti, COUNT(voto) AS votati, MAX(prezzo) AS piu_caro FROM giochi`']),
   dict(view='per_genere', task='Vista `per_genere`: per ogni `genere`, quanti giochi (`giochi`) e il prezzo medio arrotondato a 2 decimali (`prezzo_medio`), dal genere con **più giochi** (a parità, per nome del genere).',
        sol='SELECT genere, COUNT(*) AS giochi, ROUND(AVG(prezzo), 2) AS prezzo_medio FROM giochi GROUP BY genere ORDER BY giochi DESC, genere', cols=['genere', 'giochi', 'prezzo_medio'], ordered=True,
        hints=['`GROUP BY genere` e `ROUND(AVG(prezzo), 2)`.', '`ORDER BY giochi DESC, genere`']),
   dict(view='generi_ricchi', task='Vista `generi_ricchi`: i `genere` con **almeno 2** giochi e la somma dei prezzi (`incasso`), solo se l\'incasso supera **50**.',
        sol='SELECT genere, SUM(prezzo) AS incasso FROM giochi GROUP BY genere HAVING COUNT(*) >= 2 AND SUM(prezzo) > 50', cols=['genere', 'incasso'], ordered=False,
        hints=['Entrambe le condizioni riguardano i gruppi: vanno in `HAVING`.', '`HAVING COUNT(*) >= 2 AND SUM(prezzo) > 50`']),
  ]))

# ---------------------------------------------------------------- 5
section('Funzioni e condizioni', 'testo, concatenare, SUBSTR, CASE, conteggi condizionali', 's5', [
 dict(id='01-testo', title='Funzioni sul testo', type='code', data=EROI,
  expl="""SQL ha funzioni per trasformare il testo:

| Funzione | Esempio | Risultato |
|---|---|---|
| `UPPER(t)` | `UPPER('ada')` | `ADA` |
| `LOWER(t)` | `LOWER('ADA')` | `ada` |
| `LENGTH(t)` | `LENGTH('Ada')` | `3` |

```sql
SELECT UPPER(nome) AS grido FROM eroi;
```""",
  ex="SELECT nome, LENGTH(nome) AS lettere FROM eroi;",
  task="Mostra la classe in **maiuscolo** (colonna `classe`) e la **lunghezza** del nome (colonna `lettere`) di ogni eroe.",
  sol="SELECT UPPER(classe) AS classe, LENGTH(nome) AS lettere FROM eroi;", cols=['classe', 'lettere'], ordered=False,
  hints=['`UPPER(classe)` e `LENGTH(nome)`.', 'Ricordati gli alias `AS classe` e `AS lettere`.']),
 dict(id='02-concat', title='Unire testi con ||', type='code', data=EROI,
  expl="""L'operatore `||` **unisce** (concatena) due testi:

```sql
SELECT nome || ' di ' || citta AS titolo FROM eroi;
```

→ `Ada di Roma`. Se uno dei due pezzi è `NULL`, il risultato è `NULL`.""",
  ex="SELECT nome || '!' AS saluto FROM eroi;",
  task="Mostra una colonna `scheda` come `Ada (maga)`: il nome, uno spazio e la classe tra parentesi.",
  sol="SELECT nome || ' (' || classe || ')' AS scheda FROM eroi;", cols=['scheda'], ordered=False,
  hints=['I pezzi sono: nome, \' (\', classe, \')\'.', "`nome || ' (' || classe || ')' AS scheda`"]),
 dict(id='03-substr', title='Un pezzo di testo: SUBSTR', type='code', data=EROI,
  expl="""`SUBSTR(testo, inizio, lunghezza)` prende un pezzo di testo. Le posizioni partono da **1**:

```sql
SELECT SUBSTR('Brando', 1, 3);   -- 'Bra'
SELECT SUBSTR('Brando', 4);      -- 'ndo' (fino alla fine)
```""",
  ex="SELECT nome, SUBSTR(nome, 1, 1) AS iniziale FROM eroi;",
  task="Mostra `nome` e una colonna `sigla` con le **prime 3 lettere** della classe in **maiuscolo** (per esempio `GUE`).",
  sol="SELECT nome, UPPER(SUBSTR(classe, 1, 3)) AS sigla FROM eroi;", cols=['nome', 'sigla'], ordered=False,
  hints=['Le funzioni si possono annidare: una dentro l\'altra.', '`UPPER(SUBSTR(classe, 1, 3)) AS sigla`']),
 dict(id='04-case', title='Decidere con CASE', type='code', data=EROI,
  expl="""`CASE` sceglie un valore in base a delle condizioni, come un "se… allora…":

```sql
SELECT nome,
  CASE
    WHEN livello >= 12 THEN 'esperto'
    WHEN livello >= 7 THEN 'medio'
    ELSE 'novizio'
  END AS grado
FROM eroi;
```

Le condizioni si controllano **in ordine**: vince la prima vera. `ELSE` vale quando nessuna è vera.""",
  ex="SELECT nome, CASE WHEN oro > 300 THEN 'ricco' ELSE 'normale' END AS stato FROM eroi;",
  task="Mostra `nome` e `taglia`: `grande` se l'oro è **almeno 400**, `media` se è **almeno 100**, altrimenti `piccola`.",
  sol="SELECT nome, CASE WHEN oro >= 400 THEN 'grande' WHEN oro >= 100 THEN 'media' ELSE 'piccola' END AS taglia FROM eroi;", cols=['nome', 'taglia'], ordered=False,
  hints=['Metti prima la condizione più "alta" (≥ 400).', "`CASE WHEN oro >= 400 THEN 'grande' WHEN oro >= 100 THEN 'media' ELSE 'piccola' END AS taglia`"]),
 dict(id='05-conteggio-condizionale', title='Contare con una condizione', type='code', data=EROI,
  expl="""Un trucco utilissimo: `SUM(CASE WHEN … THEN 1 ELSE 0 END)` conta le righe che rispettano una condizione, **dentro ogni gruppo**:

```sql
SELECT citta,
  SUM(CASE WHEN classe = 'guerriero' THEN 1 ELSE 0 END) AS guerrieri
FROM eroi
GROUP BY citta;
```""",
  ex="SELECT SUM(CASE WHEN oro > 100 THEN 1 ELSE 0 END) AS benestanti FROM eroi;",
  task="Per ogni `classe`, mostra quanti eroi hanno livello **almeno 10** (colonna `esperti`) e quanti **meno di 10** (colonna `novizi`).",
  sol="SELECT classe, SUM(CASE WHEN livello >= 10 THEN 1 ELSE 0 END) AS esperti, SUM(CASE WHEN livello < 10 THEN 1 ELSE 0 END) AS novizi FROM eroi GROUP BY classe;", cols=['classe', 'esperti', 'novizi'], ordered=False,
  hints=['Due `SUM(CASE …)`, uno per colonna, e `GROUP BY classe`.', '`SUM(CASE WHEN livello >= 10 THEN 1 ELSE 0 END) AS esperti`']),
], dict(title='Boss: lo scriba dei titoli', data=GIOCHI,
  expl="Lo scriba vuole tre elenchi ben formattati. Crea tre viste (`CREATE VIEW nome AS SELECT …;`).",
  phases=[
   dict(view='etichette', task='Vista `etichette`: una colonna `etichetta` come `PIXEL QUEST (2019)`: titolo in maiuscolo, spazio, anno tra parentesi.',
        sol="SELECT UPPER(titolo) || ' (' || anno || ')' AS etichetta FROM giochi", cols=['etichetta'], ordered=False,
        hints=['`UPPER(titolo)` e `||`.', "`UPPER(titolo) || ' (' || anno || ')' AS etichetta`"]),
   dict(view='fasce', task='Vista `fasce`: `titolo` e `fascia`: `economico` se il prezzo è sotto 15, `normale` fino a 30 compreso, altrimenti `premium`.',
        sol="SELECT titolo, CASE WHEN prezzo < 15 THEN 'economico' WHEN prezzo <= 30 THEN 'normale' ELSE 'premium' END AS fascia FROM giochi", cols=['titolo', 'fascia'], ordered=False,
        hints=['Usa `CASE` con due `WHEN` e un `ELSE`.', "`CASE WHEN prezzo < 15 THEN 'economico' WHEN prezzo <= 30 THEN 'normale' ELSE 'premium' END`"]),
   dict(view='qualita', task='Vista `qualita`: per ogni `genere`, quanti giochi hanno voto **almeno 8** (`belli`) e quanti non hanno voto (`da_votare`).',
        sol='SELECT genere, SUM(CASE WHEN voto >= 8 THEN 1 ELSE 0 END) AS belli, SUM(CASE WHEN voto IS NULL THEN 1 ELSE 0 END) AS da_votare FROM giochi GROUP BY genere', cols=['genere', 'belli', 'da_votare'], ordered=False,
        hints=['Due `SUM(CASE …)` con `GROUP BY genere`.', '`SUM(CASE WHEN voto IS NULL THEN 1 ELSE 0 END) AS da_votare`']),
  ]))

# ---------------------------------------------------------------- 6
section('Più tabelle: JOIN', 'chiavi, INNER JOIN, alias, JOIN + filtri, LEFT JOIN, tre tabelle', 's6', [
 dict(id='01-chiavi', title='Tabelle collegate dalle chiavi', type='code', data=NEGOZIO,
  expl="""I dati veri stanno in **più tabelle collegate**. Nel negozio:
- `clienti(id, nome, citta)` e `prodotti(id, nome, categoria, prezzo)`
- `ordini(id, cliente_id, prodotto_id, quantita, giorno)`

La colonna `id` è la **chiave primaria**: identifica ogni riga. In `ordini`, `cliente_id` contiene l'id di un cliente: è una **chiave esterna**, un "puntatore" a un'altra tabella.

Prima di unire le tabelle, guardiamo gli ordini da soli.""",
  ex="SELECT * FROM ordini WHERE quantita > 1;",
  task="Mostra `id`, `cliente_id` e `quantita` degli ordini del cliente con **id 1** (Ada).",
  sol="SELECT id, cliente_id, quantita FROM ordini WHERE cliente_id = 1;", cols=['id', 'cliente_id', 'quantita'], ordered=False,
  hints=['Il filtro è sulla chiave esterna: `cliente_id = 1`.', '`SELECT id, cliente_id, quantita FROM ordini WHERE cliente_id = 1;`']),
 dict(id='02-join', title='Unire due tabelle: JOIN', type='code', data=NEGOZIO,
  expl="""`JOIN … ON …` affianca le righe di due tabelle quando la condizione è vera:

```sql
SELECT ordini.id, clienti.nome
FROM ordini
JOIN clienti ON clienti.id = ordini.cliente_id;
```

Per ogni ordine si cerca il cliente con lo stesso id. Quando due tabelle hanno colonne con lo stesso nome (`id`, `nome`) si scrive `tabella.colonna`.""",
  ex="SELECT ordini.id, prodotti.nome FROM ordini JOIN prodotti ON prodotti.id = ordini.prodotto_id;",
  task="Mostra per ogni ordine il suo `id` e il **nome del cliente** (colonna `cliente`).",
  sol="SELECT ordini.id, clienti.nome AS cliente FROM ordini JOIN clienti ON clienti.id = ordini.cliente_id;", cols=['id', 'cliente'], ordered=False,
  hints=['La condizione è `clienti.id = ordini.cliente_id`.', '`SELECT ordini.id, clienti.nome AS cliente FROM ordini JOIN clienti ON clienti.id = ordini.cliente_id;`']),
 dict(id='03-alias-tabelle', title='Nomi brevi per le tabelle', type='code', data=NEGOZIO,
  expl="""Scrivere `ordini.cliente_id` ogni volta è lungo: si dà un **alias** alla tabella.

```sql
SELECT o.id, p.nome, o.quantita
FROM ordini AS o
JOIN prodotti AS p ON p.id = o.prodotto_id;
```

`o` sta per `ordini`, `p` per `prodotti`.""",
  ex="SELECT c.nome, o.giorno FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id;",
  task="Usando gli alias, mostra per ogni ordine il nome del prodotto (`prodotto`) e la `quantita`.",
  sol="SELECT p.nome AS prodotto, o.quantita FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id;", cols=['prodotto', 'quantita'], ordered=False,
  hints=['`FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id`', 'Seleziona `p.nome AS prodotto, o.quantita`.']),
 dict(id='04-join-where', title='JOIN con filtri e calcoli', type='code', data=NEGOZIO,
  expl="""Dopo il `JOIN` puoi usare tutto quello che conosci: `WHERE`, calcoli, `ORDER BY`. Le colonne di entrambe le tabelle sono disponibili:

```sql
SELECT p.nome, o.quantita * p.prezzo AS spesa
FROM ordini AS o
JOIN prodotti AS p ON p.id = o.prodotto_id
WHERE p.categoria = 'armi';
```""",
  ex="SELECT o.id FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE p.prezzo > 30;",
  task="Mostra `giorno`, il nome del prodotto (`prodotto`) e la `spesa` (quantità × prezzo) degli ordini con spesa **superiore a 40**, dalla spesa più alta (a parità di spesa, dal giorno più vecchio).",
  sol="SELECT o.giorno, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE o.quantita * p.prezzo > 40 ORDER BY spesa DESC, o.giorno;", cols=['giorno', 'prodotto', 'spesa'], ordered=True,
  hints=['La spesa è `o.quantita * p.prezzo`.', 'Filtra con `WHERE o.quantita * p.prezzo > 40` e ordina con `ORDER BY spesa DESC, o.giorno`.']),
 dict(id='05-join-group', title='JOIN e GROUP BY', type='code', data=NEGOZIO,
  expl="""Unendo `JOIN` e `GROUP BY` ottieni riassunti per cliente, per categoria…

```sql
SELECT c.nome, COUNT(*) AS ordini
FROM ordini AS o
JOIN clienti AS c ON c.id = o.cliente_id
GROUP BY c.nome;
```

Puoi anche **concatenare più JOIN**: `FROM ordini AS o JOIN clienti AS c ON … JOIN prodotti AS p ON …` unisce tre tabelle.""",
  ex="SELECT p.categoria, SUM(o.quantita) AS pezzi FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY p.categoria;",
  task="Per ogni cliente che ha ordinato, mostra il nome (`cliente`) e quanto ha **speso in totale** (`totale`, somma di quantità × prezzo).",
  sol="SELECT c.nome AS cliente, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY c.nome;", cols=['cliente', 'totale'], ordered=False,
  hints=['Servono due `JOIN`: uno per il cliente e uno per il prezzo del prodotto.', '`SUM(o.quantita * p.prezzo) AS totale … GROUP BY c.nome`']),
 dict(id='06-left-join', title='Tenere anche chi non ha corrispondenze: LEFT JOIN', type='code', data=NEGOZIO,
  expl="""Il `JOIN` normale tiene solo le righe che **trovano** un abbinamento: Dea non ha mai ordinato, quindi sparisce.

`LEFT JOIN` tiene **tutte** le righe della tabella di sinistra; dove manca l'abbinamento, le colonne dell'altra tabella valgono `NULL`:

```sql
SELECT c.nome, o.id
FROM clienti AS c
LEFT JOIN ordini AS o ON o.cliente_id = c.id;
```""",
  ex="SELECT p.nome, o.id FROM prodotti AS p LEFT JOIN ordini AS o ON o.prodotto_id = p.id;",
  task="Mostra **tutti** i clienti (`cliente`) con il **numero dei loro ordini** (`ordini`): Dea deve comparire con 0.",
  sol="SELECT c.nome AS cliente, COUNT(o.id) AS ordini FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome;", cols=['cliente', 'ordini'], ordered=False,
  hints=['Parti da `clienti` e usa `LEFT JOIN ordini`.', '`COUNT(o.id)` non conta i NULL: per Dea fa 0. Con `COUNT(*)` farebbe 1!']),
 dict(id='07-chi-manca', title='Trovare chi manca', type='code', data=NEGOZIO,
  expl="""Combinando `LEFT JOIN` e `IS NULL` trovi le righe **senza** abbinamento:

```sql
SELECT c.nome
FROM clienti AS c
LEFT JOIN ordini AS o ON o.cliente_id = c.id
WHERE o.id IS NULL;
```

→ i clienti che non hanno mai ordinato.""",
  ex="SELECT c.nome FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id WHERE o.id IS NULL;",
  task="Mostra il `nome` dei **prodotti che nessuno ha mai ordinato**.",
  sol="SELECT p.nome FROM prodotti AS p LEFT JOIN ordini AS o ON o.prodotto_id = p.id WHERE o.id IS NULL;", cols=['nome'], ordered=False,
  hints=['Parti da `prodotti` e fai `LEFT JOIN ordini`.', '`WHERE o.id IS NULL` tiene solo chi non ha ordini.']),
], dict(title='Boss: il mercante dei tre registri', data=NEGOZIO,
  expl="Il mercante tiene clienti, prodotti e ordini in tre registri separati. Crea tre viste (`CREATE VIEW nome AS SELECT …;`).",
  phases=[
   dict(view='scontrini', task='Vista `scontrini`: per ogni ordine `cliente` (nome), `prodotto` (nome) e `spesa` (quantità × prezzo), ordinati per id dell\'ordine.',
        sol='SELECT c.nome AS cliente, p.nome AS prodotto, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN clienti AS c ON c.id = o.cliente_id JOIN prodotti AS p ON p.id = o.prodotto_id ORDER BY o.id', cols=['cliente', 'prodotto', 'spesa'], ordered=True,
        hints=['Due `JOIN` su `ordini`.', '`ORDER BY o.id`']),
   dict(view='incasso_categorie', task='Vista `incasso_categorie`: per ogni `categoria` di prodotto **ordinata almeno una volta**, l\'`incasso` totale, dalla più redditizia.',
        sol='SELECT p.categoria, SUM(o.quantita * p.prezzo) AS incasso FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY p.categoria ORDER BY incasso DESC', cols=['categoria', 'incasso'], ordered=True,
        hints=['`JOIN` tra ordini e prodotti, `GROUP BY p.categoria`.', '`ORDER BY incasso DESC`']),
   dict(view='clienti_attivi', task='Vista `clienti_attivi`: **tutti** i clienti con `nome`, numero di ordini (`ordini`) e pezzi totali (`pezzi`, 0 per chi non ha ordinato), in ordine di nome.',
        sol='SELECT c.nome, COUNT(o.id) AS ordini, COALESCE(SUM(o.quantita), 0) AS pezzi FROM clienti AS c LEFT JOIN ordini AS o ON o.cliente_id = c.id GROUP BY c.nome ORDER BY c.nome', cols=['nome', 'ordini', 'pezzi'], ordered=True,
        hints=['`LEFT JOIN` per tenere anche Dea; `COUNT(o.id)` per non contare i NULL.', '`SUM` di niente è NULL: `COALESCE(SUM(o.quantita), 0)`.']),
  ]))

# ---------------------------------------------------------------- 7
section('Sottoquery e insiemi', 'sottoquery, IN, EXISTS, FROM, UNION, WITH', 's7', [
 dict(id='01-scalare', title='Una query dentro l\'altra', type='code', data=EROI,
  expl="""Una **sottoquery** è una `SELECT` tra parentesi dentro un'altra query. Se restituisce **un solo valore** la puoi usare come un numero:

```sql
SELECT nome FROM eroi
WHERE livello > (SELECT AVG(livello) FROM eroi);
```

Prima si calcola la media, poi si confronta ogni eroe con quel valore.""",
  ex="SELECT nome FROM eroi WHERE oro = (SELECT MAX(oro) FROM eroi);",
  task="Mostra `nome` e `oro` degli eroi con oro **superiore alla media**.",
  sol="SELECT nome, oro FROM eroi WHERE oro > (SELECT AVG(oro) FROM eroi);", cols=['nome', 'oro'], ordered=False,
  hints=['La sottoquery è `(SELECT AVG(oro) FROM eroi)`.', '`WHERE oro > (SELECT AVG(oro) FROM eroi)`']),
 dict(id='02-in-sottoquery', title='IN con una sottoquery', type='code', data=NEGOZIO,
  expl="""Se la sottoquery restituisce **una colonna con tanti valori**, si usa con `IN`:

```sql
SELECT nome FROM clienti
WHERE id IN (SELECT cliente_id FROM ordini WHERE quantita > 1);
```

→ i clienti che hanno fatto almeno un ordine con più di un pezzo.""",
  ex="SELECT nome FROM prodotti WHERE id IN (SELECT prodotto_id FROM ordini);",
  task="Mostra il `nome` dei clienti che hanno ordinato **almeno un prodotto della categoria armi** (usa `IN` con sottoquery).",
  sol="SELECT nome FROM clienti WHERE id IN (SELECT o.cliente_id FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE p.categoria = 'armi');", cols=['nome'], ordered=False,
  hints=['La sottoquery deve restituire gli id dei clienti che hanno ordinato armi.', 'Dentro la sottoquery serve un `JOIN` tra ordini e prodotti.']),
 dict(id='03-exists', title='Esiste? EXISTS e NOT EXISTS', type='code', data=NEGOZIO,
  expl="""`EXISTS (sottoquery)` è vero se la sottoquery restituisce **almeno una riga**. La sottoquery può usare la riga esterna:

```sql
SELECT c.nome FROM clienti AS c
WHERE EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id);
```

`NOT EXISTS` è il contrario: nessuna riga.""",
  ex="SELECT p.nome FROM prodotti AS p WHERE EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id AND o.quantita > 1);",
  task="Mostra il `nome` dei clienti che **non** hanno mai ordinato, usando `NOT EXISTS`.",
  sol="SELECT c.nome FROM clienti AS c WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id);", cols=['nome'], ordered=False,
  hints=['Collega la sottoquery al cliente esterno: `o.cliente_id = c.id`.', '`WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.cliente_id = c.id)`']),
 dict(id='04-from', title='Una sottoquery come tabella', type='code', data=EROI,
  expl="""Una sottoquery nel `FROM` diventa una **tabella temporanea**, a cui serve un alias:

```sql
SELECT MAX(totale) AS record
FROM (SELECT classe, SUM(oro) AS totale FROM eroi GROUP BY classe) AS t;
```

Così puoi fare un riassunto **di un riassunto**.""",
  ex="SELECT AVG(n) AS media FROM (SELECT citta, COUNT(*) AS n FROM eroi GROUP BY citta) AS t;",
  task="Calcola la **media** (colonna `media`) del numero di eroi per classe: prima conta gli eroi di ogni classe, poi fai la media di quei conteggi.",
  sol="SELECT AVG(quanti) AS media FROM (SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe) AS t;", cols=['media'], ordered=False,
  hints=['La sottoquery è `SELECT classe, COUNT(*) AS quanti FROM eroi GROUP BY classe`.', '`SELECT AVG(quanti) AS media FROM (…) AS t;`']),
 dict(id='05-union', title='Unire due risultati: UNION', type='code', data=NEGOZIO,
  expl="""`UNION` mette **una sotto l'altra** le righe di due query con le stesse colonne (togliendo i doppioni; `UNION ALL` li tiene):

```sql
SELECT nome FROM clienti
UNION
SELECT nome FROM prodotti;
```""",
  ex="SELECT citta FROM clienti WHERE nome = 'Ada' UNION SELECT citta FROM clienti WHERE nome = 'Bob';",
  task="Mostra in un'unica colonna `nome` sia i nomi dei clienti di **Roma** sia i nomi dei prodotti della categoria **armi**.",
  sol="SELECT nome FROM clienti WHERE citta = 'Roma' UNION SELECT nome FROM prodotti WHERE categoria = 'armi';", cols=['nome'], ordered=False,
  hints=['Due `SELECT nome` con il loro `WHERE`, unite da `UNION`.', "`SELECT nome FROM clienti WHERE citta = 'Roma' UNION SELECT nome FROM prodotti WHERE categoria = 'armi';`"]),
 dict(id='06-with', title='Dare un nome a una sottoquery: WITH', type='code', data=NEGOZIO,
  expl="""Quando una sottoquery diventa lunga, `WITH` le dà un **nome** e la scrive **prima** della query principale (si chiama CTE):

```sql
WITH spese AS (
  SELECT cliente_id, SUM(quantita) AS pezzi FROM ordini GROUP BY cliente_id
)
SELECT * FROM spese WHERE pezzi > 2;
```

È più leggibile di una sottoquery annidata.""",
  ex="WITH romani AS (SELECT * FROM clienti WHERE citta = 'Roma') SELECT nome FROM romani;",
  task="Con `WITH` calcola per ogni ordine la spesa (quantità × prezzo) in una CTE chiamata `spese` (colonne `cliente_id`, `spesa`); poi mostra `cliente_id` e la spesa **massima** di ciascun cliente (colonna `massima`).",
  sol="WITH spese AS (SELECT o.cliente_id, o.quantita * p.prezzo AS spesa FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id) SELECT cliente_id, MAX(spesa) AS massima FROM spese GROUP BY cliente_id;", cols=['cliente_id', 'massima'], ordered=False,
  hints=['Dentro la CTE: `JOIN` tra ordini e prodotti.', 'Fuori: `SELECT cliente_id, MAX(spesa) AS massima FROM spese GROUP BY cliente_id`']),
], dict(title='Boss: l\'oracolo delle domande annidate', data=NEGOZIO,
  expl="L'oracolo risponde solo a domande dentro altre domande. Crea tre viste (`CREATE VIEW nome AS …;`).",
  phases=[
   dict(view='sopra_media', task='Vista `sopra_media`: `nome` e `prezzo` dei prodotti più cari della **media** dei prezzi.',
        sol='SELECT nome, prezzo FROM prodotti WHERE prezzo > (SELECT AVG(prezzo) FROM prodotti)', cols=['nome', 'prezzo'], ordered=False,
        hints=['Una sottoquery con `AVG(prezzo)`.', '`WHERE prezzo > (SELECT AVG(prezzo) FROM prodotti)`']),
   dict(view='mai_venduti', task='Vista `mai_venduti`: `nome` e `categoria` dei prodotti che **nessuno** ha ordinato, usando `NOT EXISTS`.',
        sol='SELECT p.nome, p.categoria FROM prodotti AS p WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id)', cols=['nome', 'categoria'], ordered=False,
        hints=['Collega la sottoquery con `o.prodotto_id = p.id`.', '`WHERE NOT EXISTS (SELECT 1 FROM ordini AS o WHERE o.prodotto_id = p.id)`']),
   dict(view='miglior_cliente', task='Vista `miglior_cliente`: usando `WITH`, calcola il totale speso da ogni cliente e mostra `nome` e `totale` del cliente che ha speso **di più**.',
        sol='WITH tot AS (SELECT o.cliente_id, SUM(o.quantita * p.prezzo) AS totale FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id GROUP BY o.cliente_id) SELECT c.nome, t.totale FROM tot AS t JOIN clienti AS c ON c.id = t.cliente_id WHERE t.totale = (SELECT MAX(totale) FROM tot)', cols=['nome', 'totale'], ordered=False,
        hints=['La CTE `tot` ha `cliente_id` e `totale`.', 'Poi `JOIN clienti` e tieni la riga con `totale = (SELECT MAX(totale) FROM tot)` (oppure `ORDER BY totale DESC LIMIT 1`).']),
  ]))

# ---------------------------------------------------------------- 8
section('Modificare i dati', 'INSERT, UPDATE, DELETE, transazioni', 's8', [
 dict(id='01-insert', title='Aggiungere una riga: INSERT', type='code', data=EROI,
  expl="""`INSERT INTO` aggiunge righe. Si elencano le colonne e poi i valori **nello stesso ordine**:

```sql
INSERT INTO eroi (nome, classe, livello, oro, citta)
VALUES ('Zoe', 'maga', 1, 0, 'Roma');
```

L'`id` (chiave primaria intera) se non lo indichi viene assegnato da solo.""",
  ex="INSERT INTO eroi (nome, classe, livello, oro) VALUES ('Leo', 'ladro', 2, 10);",
  task="Aggiungi l'eroe `Luna`, classe `chierica`, livello `4`, oro `60`, città `Torino`.",
  sol="INSERT INTO eroi (nome, classe, livello, oro, citta) VALUES ('Luna', 'chierica', 4, 60, 'Torino');",
  tests=[('ora gli eroi sono 9', 'SELECT COUNT(*) = 9 FROM eroi;'),
         ('Luna c\'è con i dati giusti', "SELECT COUNT(*) = 1 FROM eroi WHERE nome = 'Luna' AND classe = 'chierica' AND livello = 4 AND oro = 60 AND citta = 'Torino';")],
  hints=['Colonne tra parentesi, poi `VALUES (…)` con i valori nello stesso ordine.', "`INSERT INTO eroi (nome, classe, livello, oro, citta) VALUES ('Luna', 'chierica', 4, 60, 'Torino');`"]),
 dict(id='02-insert-piu', title='Più righe e colonne mancanti', type='code', data=EROI,
  expl="""Con un solo `INSERT` puoi aggiungere **più righe**, separando i gruppi di valori con virgole:

```sql
INSERT INTO eroi (nome, classe) VALUES ('Max', 'mago'), ('Noa', 'ladra');
```

Le colonne che non indichi restano `NULL` (o prendono il valore predefinito della tabella).""",
  ex="INSERT INTO eroi (nome, classe, livello) VALUES ('Ugo', 'guerriero', 1), ('Vera', 'maga', 1);",
  task="Con **un solo** `INSERT` aggiungi due reclute senza città e senza oro: `Teo` (`guerriero`, livello 1) e `Uma` (`maga`, livello 2).",
  sol="INSERT INTO eroi (nome, classe, livello) VALUES ('Teo', 'guerriero', 1), ('Uma', 'maga', 2);",
  tests=[('due eroi in più', 'SELECT COUNT(*) = 10 FROM eroi;'),
         ('Teo e Uma con i livelli giusti', "SELECT COUNT(*) = 2 FROM eroi WHERE (nome = 'Teo' AND classe = 'guerriero' AND livello = 1) OR (nome = 'Uma' AND classe = 'maga' AND livello = 2);"),
         ('niente città né oro', "SELECT COUNT(*) = 2 FROM eroi WHERE nome IN ('Teo', 'Uma') AND citta IS NULL AND oro IS NULL;")],
  hints=['Indica solo le colonne `nome, classe, livello`.', "`VALUES ('Teo', 'guerriero', 1), ('Uma', 'maga', 2);`"]),
 dict(id='03-update', title='Cambiare dati: UPDATE', type='code', data=EROI,
  expl="""`UPDATE` modifica le righe esistenti:

```sql
UPDATE eroi SET citta = 'Roma' WHERE nome = 'Elsa';
```

⚠️ Il `WHERE` è fondamentale: **senza**, la modifica vale per **tutte** le righe!""",
  ex="UPDATE eroi SET classe = 'arcimaga' WHERE nome = 'Ada';",
  task="Ivo si trasferisce a `Genova`: aggiorna solo la sua città.",
  sol="UPDATE eroi SET citta = 'Genova' WHERE nome = 'Ivo';",
  tests=[('Ivo vive a Genova', "SELECT citta = 'Genova' FROM eroi WHERE nome = 'Ivo';"),
         ('gli altri non sono cambiati', "SELECT COUNT(*) = 1 FROM eroi WHERE citta = 'Genova';")],
  hints=['`SET colonna = valore` e poi `WHERE` per scegliere la riga.', "`UPDATE eroi SET citta = 'Genova' WHERE nome = 'Ivo';`"]),
 dict(id='04-update-calcolo', title='UPDATE con un calcolo', type='code', data=EROI,
  expl="""Nel `SET` puoi usare il **valore attuale** della colonna:

```sql
UPDATE eroi SET livello = livello + 1 WHERE classe = 'maga';
```

Ogni maga sale di un livello. Puoi cambiare più colonne: `SET a = …, b = …`.""",
  ex="UPDATE eroi SET oro = oro - 10 WHERE oro > 100;",
  task="Premio per i guerrieri: aumenta di **50** l'oro e di **1** il livello di **tutti i guerrieri**.",
  sol="UPDATE eroi SET oro = oro + 50, livello = livello + 1 WHERE classe = 'guerriero';",
  tests=[('Brando ha 170 d\'oro e livello 9', "SELECT oro = 170 AND livello = 9 FROM eroi WHERE nome = 'Brando';"),
         ('Ivo ha 350 d\'oro e livello 13', "SELECT oro = 350 AND livello = 13 FROM eroi WHERE nome = 'Ivo';"),
         ('le maghe non cambiano', "SELECT oro = 340 AND livello = 12 FROM eroi WHERE nome = 'Ada';")],
  hints=['Due assegnazioni nello stesso `SET`, separate da virgola.', "`UPDATE eroi SET oro = oro + 50, livello = livello + 1 WHERE classe = 'guerriero';`"]),
 dict(id='05-delete', title='Cancellare righe: DELETE', type='code', data=EROI,
  expl="""`DELETE FROM` cancella le righe che rispettano il `WHERE`:

```sql
DELETE FROM eroi WHERE oro = 0;
```

⚠️ Come per `UPDATE`: **senza `WHERE` cancella tutta la tabella**.""",
  ex="DELETE FROM eroi WHERE nome = 'Dario';",
  task="Cancella gli eroi che hanno **meno di 100** d'oro.",
  sol="DELETE FROM eroi WHERE oro < 100;",
  tests=[('restano 6 eroi', 'SELECT COUNT(*) = 6 FROM eroi;'),
         ('nessuno con meno di 100', 'SELECT COUNT(*) = 0 FROM eroi WHERE oro < 100;')],
  hints=['Il filtro è `oro < 100`.', '`DELETE FROM eroi WHERE oro < 100;`']),
 dict(id='06-transazioni', title='Tutto o niente: le transazioni', type='predict', data="""CREATE TABLE conti (nome TEXT, saldo INTEGER);
INSERT INTO conti VALUES ('Ada', 100), ('Bob', 50);""",
  expl="""Una **transazione** raggruppa più modifiche: o vanno a buon fine **tutte** o **nessuna**.

```sql
BEGIN;                                   -- inizia
UPDATE conti SET saldo = saldo - 30 WHERE nome = 'Ada';
UPDATE conti SET saldo = saldo + 30 WHERE nome = 'Bob';
COMMIT;                                  -- conferma
```

Con `ROLLBACK` al posto di `COMMIT` tutte le modifiche dalla `BEGIN` vengono **annullate**.""",
  ex="BEGIN; DELETE FROM conti; ROLLBACK; SELECT COUNT(*) FROM conti;",
  task="Prevedi la tabella restituita dall'ultima query e compilala nell'editor (nomi delle colonne nella prima riga).",
  code="""BEGIN;
UPDATE conti SET saldo = saldo - 30 WHERE nome = 'Ada';
UPDATE conti SET saldo = saldo + 30 WHERE nome = 'Bob';
COMMIT;
BEGIN;
UPDATE conti SET saldo = 0;
ROLLBACK;
SELECT nome, saldo FROM conti ORDER BY nome;""",
  hints=['La prima transazione è confermata: Ada 70, Bob 80.', 'La seconda è annullata con `ROLLBACK`.']),
], dict(title='Boss: il magazzino in disordine', data=NEGOZIO,
  expl="Il magazzino va sistemato. Scrivi **in ordine** le istruzioni di tutte e tre le fasi: ogni fase toglie una vita al boss.",
  phases=[
   dict(task='Aggiungi il prodotto `elmo` (categoria `armi`, prezzo `30`) e un ordine di **Dea** (cliente 4) per **2** elmi il giorno `2026-01-15`. Suggerimento: l\'elmo avrà id 6.',
        tests=[('elmo aggiunto', "SELECT COUNT(*) = 1 FROM prodotti WHERE nome = 'elmo' AND categoria = 'armi' AND prezzo IN (30, 27);"),
               ('ordine di Dea', "SELECT COUNT(*) = 1 FROM ordini AS o JOIN prodotti AS p ON p.id = o.prodotto_id WHERE o.cliente_id = 4 AND p.nome = 'elmo' AND o.quantita = 2 AND o.giorno = '2026-01-15';")],
        hints=['Due `INSERT`: prima il prodotto, poi l\'ordine.', "`INSERT INTO ordini (cliente_id, prodotto_id, quantita, giorno) VALUES (4, 6, 2, '2026-01-15');`"]),
   dict(task='Saldi! Sconta del **10%** (prezzo × 0.9, arrotondato all\'intero con `ROUND`) tutti i prodotti della categoria `armi`.',
        tests=[('spada a 45', "SELECT prezzo = 45 FROM prodotti WHERE nome = 'spada';"),
               ('arco a 36', "SELECT prezzo = 36 FROM prodotti WHERE nome = 'arco';"),
               ('mappa invariata', "SELECT prezzo = 12 FROM prodotti WHERE nome = 'mappa';")],
        hints=['`UPDATE … SET prezzo = ROUND(prezzo * 0.9) WHERE categoria = \'armi\'`', 'Le pozioni e le mappe non sono armi.']),
   dict(task='Cancella gli ordini con **quantità maggiore di 5** e poi i **clienti che non hanno più ordini**.',
        tests=[('ordine grande cancellato', 'SELECT COUNT(*) = 0 FROM ordini WHERE quantita > 5;'),
               ('Cid non ha più ordini ed è stato cancellato', "SELECT COUNT(*) = 0 FROM clienti WHERE nome = 'Cid';"),
               ('restano Ada, Bob e Dea', 'SELECT COUNT(*) = 3 FROM clienti;')],
        hints=['Prima `DELETE FROM ordini WHERE quantita > 5;`', 'Poi `DELETE FROM clienti WHERE id NOT IN (SELECT cliente_id FROM ordini);`']),
  ]))

# ---------------------------------------------------------------- 9
section('Creare un database', 'CREATE TABLE, chiavi, vincoli, chiavi esterne, ALTER, indici, viste', 's9', [
 dict(id='01-create', title='Creare una tabella', type='code', data='',
  expl="""`CREATE TABLE` crea una tabella nuova, con il **nome** e il **tipo** di ogni colonna:

```sql
CREATE TABLE pozioni (
  nome TEXT,
  effetto TEXT,
  prezzo INTEGER
);
```

Tipi principali: `INTEGER` (numeri interi), `REAL` (con la virgola), `TEXT` (testo).""",
  ex="CREATE TABLE mostri (nome TEXT, forza INTEGER);",
  task="Crea la tabella `armi` con le colonne `nome` (testo), `danno` (intero) e `peso` (numero con la virgola).",
  sol="CREATE TABLE armi (nome TEXT, danno INTEGER, peso REAL);",
  tests=[('la tabella armi esiste', "SELECT COUNT(*) = 1 FROM sqlite_master WHERE type = 'table' AND name = 'armi';"),
         ('colonne nome, danno, peso', "SELECT group_concat(name, ',') = 'nome,danno,peso' FROM (SELECT name FROM pragma_table_info('armi') ORDER BY cid);"),
         ('tipi TEXT, INTEGER, REAL', "SELECT group_concat(upper(type), ',') = 'TEXT,INTEGER,REAL' FROM (SELECT type FROM pragma_table_info('armi') ORDER BY cid);")],
  hints=['Dentro le parentesi: `nome TIPO`, separati da virgole.', '`CREATE TABLE armi (nome TEXT, danno INTEGER, peso REAL);`']),
 dict(id='02-chiave', title='Chiave primaria e NOT NULL', type='code', data='',
  expl="""- `PRIMARY KEY` → la colonna **identifica** ogni riga (niente doppioni). Un `INTEGER PRIMARY KEY` si numera da solo.
- `NOT NULL` → la colonna è **obbligatoria**.

```sql
CREATE TABLE gilde (
  id INTEGER PRIMARY KEY,
  nome TEXT NOT NULL
);
```""",
  ex="CREATE TABLE draghi (id INTEGER PRIMARY KEY, nome TEXT NOT NULL, colore TEXT);",
  task="Crea la tabella `missioni` con `id` (intero, chiave primaria), `titolo` (testo **obbligatorio**) e `ricompensa` (intero).",
  sol="CREATE TABLE missioni (id INTEGER PRIMARY KEY, titolo TEXT NOT NULL, ricompensa INTEGER);",
  tests=[('id è la chiave primaria', "SELECT pk = 1 FROM pragma_table_info('missioni') WHERE name = 'id';"),
         ('titolo obbligatorio', "SELECT \"notnull\" = 1 FROM pragma_table_info('missioni') WHERE name = 'titolo';"),
         ('ricompensa intera', "SELECT upper(type) = 'INTEGER' FROM pragma_table_info('missioni') WHERE name = 'ricompensa';")],
  hints=['`id INTEGER PRIMARY KEY`', '`titolo TEXT NOT NULL`']),
 dict(id='03-default-check', title='Valori predefiniti e controlli', type='code', data='',
  expl="""- `DEFAULT valore` → il valore usato se nell'`INSERT` la colonna manca
- `CHECK (condizione)` → il database **rifiuta** i dati che non la rispettano

```sql
CREATE TABLE eroi (
  nome TEXT NOT NULL,
  livello INTEGER DEFAULT 1 CHECK (livello BETWEEN 1 AND 99)
);
```""",
  ex="CREATE TABLE negozio (articolo TEXT, quantita INTEGER DEFAULT 0 CHECK (quantita >= 0));",
  task="Crea la tabella `pozioni` con `nome` (testo obbligatorio) e `scorte` (intero, **predefinito 10**, che non può essere **negativo**). Poi inserisci la pozione `cura` senza indicare le scorte.",
  sol="CREATE TABLE pozioni (nome TEXT NOT NULL, scorte INTEGER DEFAULT 10 CHECK (scorte >= 0));\nINSERT INTO pozioni (nome) VALUES ('cura');",
  tests=[('la pozione cura ha 10 scorte', "SELECT scorte = 10 FROM pozioni WHERE nome = 'cura';"),
         ('c\'è un vincolo CHECK', "SELECT sql LIKE '%CHECK%' FROM sqlite_master WHERE name = 'pozioni';"),
         ('nome obbligatorio', "SELECT \"notnull\" = 1 FROM pragma_table_info('pozioni') WHERE name = 'nome';")],
  hints=['`scorte INTEGER DEFAULT 10 CHECK (scorte >= 0)`', "Poi `INSERT INTO pozioni (nome) VALUES ('cura');`"]),
 dict(id='04-unique', title='Niente doppioni: UNIQUE', type='code', data='',
  expl="""`UNIQUE` vieta che due righe abbiano lo **stesso valore** in quella colonna (pensa agli username):

```sql
CREATE TABLE giocatori (
  id INTEGER PRIMARY KEY,
  nickname TEXT UNIQUE NOT NULL
);
```

Un secondo `INSERT` con lo stesso nickname viene rifiutato con un errore.""",
  ex="CREATE TABLE tessere (codice TEXT UNIQUE, intestatario TEXT);",
  task="Crea la tabella `utenti` con `id` (chiave primaria intera) ed `email` (testo **unico** e obbligatorio). Inserisci l'utente con email `ada@pixel.it`.",
  sol="CREATE TABLE utenti (id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL);\nINSERT INTO utenti (email) VALUES ('ada@pixel.it');",
  tests=[('email unica', "SELECT COUNT(*) >= 1 FROM pragma_index_list('utenti') WHERE \"unique\" = 1;"),
         ('email obbligatoria', "SELECT \"notnull\" = 1 FROM pragma_table_info('utenti') WHERE name = 'email';"),
         ('Ada c\'è', "SELECT COUNT(*) = 1 FROM utenti WHERE email = 'ada@pixel.it';")],
  hints=['`email TEXT UNIQUE NOT NULL`', "`INSERT INTO utenti (email) VALUES ('ada@pixel.it');`"]),
 dict(id='05-foreign', title='Collegare tabelle: FOREIGN KEY', type='code', data="CREATE TABLE gilde (id INTEGER PRIMARY KEY, nome TEXT NOT NULL);\nINSERT INTO gilde VALUES (1, 'Lupi'), (2, 'Falchi');",
  expl="""`REFERENCES tabella(colonna)` dichiara una **chiave esterna**: il valore deve esistere nell'altra tabella.

```sql
CREATE TABLE membri (
  nome TEXT,
  gilda_id INTEGER REFERENCES gilde(id)
);
```

In SQLite il controllo si attiva con `PRAGMA foreign_keys = ON;` (da scrivere all'inizio).""",
  ex="CREATE TABLE ordini (id INTEGER PRIMARY KEY, cliente_id INTEGER REFERENCES clienti(id));",
  task="Attiva le chiavi esterne, crea la tabella `membri` con `nome` (testo) e `gilda_id` che fa riferimento a `gilde(id)`, e inserisci `Ada` nella gilda 2.",
  sol="PRAGMA foreign_keys = ON;\nCREATE TABLE membri (nome TEXT, gilda_id INTEGER REFERENCES gilde(id));\nINSERT INTO membri VALUES ('Ada', 2);",
  tests=[('chiave esterna verso gilde', "SELECT COUNT(*) = 1 FROM pragma_foreign_key_list('membri') WHERE \"table\" = 'gilde';"),
         ('Ada nei Falchi', "SELECT g.nome = 'Falchi' FROM membri AS m JOIN gilde AS g ON g.id = m.gilda_id WHERE m.nome = 'Ada';")],
  hints=['`gilda_id INTEGER REFERENCES gilde(id)`', "`INSERT INTO membri VALUES ('Ada', 2);`"]),
 dict(id='06-alter-index', title='Modificare una tabella e gli indici', type='code', data=EROI,
  expl="""- `ALTER TABLE tabella ADD COLUMN colonna TIPO` aggiunge una colonna a una tabella esistente.
- `CREATE INDEX nome ON tabella(colonna)` crea un **indice**: come l'indice di un libro, rende velocissime le ricerche su quella colonna.

```sql
ALTER TABLE eroi ADD COLUMN gilda TEXT;
CREATE INDEX idx_eroi_classe ON eroi(classe);
```""",
  ex="ALTER TABLE eroi ADD COLUMN titolo TEXT DEFAULT 'recluta';",
  task="Aggiungi agli eroi la colonna `fama` (intero, predefinito `0`) e crea l'indice `idx_eroi_citta` sulla colonna `citta`.",
  sol="ALTER TABLE eroi ADD COLUMN fama INTEGER DEFAULT 0;\nCREATE INDEX idx_eroi_citta ON eroi(citta);",
  tests=[('colonna fama con 0', "SELECT SUM(fama) = 0 AND COUNT(fama) = 8 FROM eroi;"),
         ('indice sulla città', "SELECT COUNT(*) = 1 FROM pragma_index_list('eroi') AS i JOIN pragma_index_info(i.name) AS c WHERE i.name = 'idx_eroi_citta' AND c.name = 'citta';")],
  hints=['`ALTER TABLE eroi ADD COLUMN fama INTEGER DEFAULT 0;`', '`CREATE INDEX idx_eroi_citta ON eroi(citta);`']),
 dict(id='07-view', title='Salvare una query: VIEW', type='code', data=EROI,
  expl="""Una **vista** è una query salvata con un nome: si usa come una tabella, ma i dati vengono sempre letti dalle tabelle vere.

```sql
CREATE VIEW maghe AS
SELECT nome, livello FROM eroi WHERE classe = 'maga';

SELECT * FROM maghe;
```""",
  ex="CREATE VIEW poveri AS SELECT nome FROM eroi WHERE oro < 100;",
  task="Crea la vista `romani` con `nome` e `oro` degli eroi di Roma, poi leggila con `SELECT * FROM romani;`.",
  sol="CREATE VIEW romani AS SELECT nome, oro FROM eroi WHERE citta = 'Roma';\nSELECT * FROM romani;",
  tests=[('la vista romani esiste', "SELECT COUNT(*) = 1 FROM sqlite_master WHERE type = 'view' AND name = 'romani';"),
         ('contiene Ada e Cleo', "SELECT group_concat(nome, ',') = 'Ada,Cleo' FROM (SELECT nome FROM romani ORDER BY nome);"),
         ('colonne nome, oro', "SELECT group_concat(name, ',') = 'nome,oro' FROM (SELECT name FROM pragma_table_info('romani') ORDER BY cid);")],
  hints=["`CREATE VIEW romani AS SELECT nome, oro FROM eroi WHERE citta = 'Roma';`", 'Poi `SELECT * FROM romani;`']),
], dict(title='Boss: l\'architetto della biblioteca', data='',
  expl="Progetta il database della biblioteca del castello, una fase alla volta. Scrivi tutte le istruzioni una sotto l'altra.",
  phases=[
   dict(task='Crea la tabella `autori` (`id` intero chiave primaria, `nome` testo **obbligatorio e unico**) e inserisci gli autori `Ada` e `Linus`.',
        tests=[('autori con id chiave primaria', "SELECT pk = 1 FROM pragma_table_info('autori') WHERE name = 'id';"),
               ('nome unico e obbligatorio', "SELECT (SELECT \"notnull\" FROM pragma_table_info('autori') WHERE name = 'nome') = 1 AND (SELECT COUNT(*) FROM pragma_index_list('autori') WHERE \"unique\" = 1) >= 1;"),
               ('due autori', 'SELECT COUNT(*) = 2 FROM autori;')],
        hints=['`CREATE TABLE autori (id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE);`', "`INSERT INTO autori (nome) VALUES ('Ada'), ('Linus');`"]),
   dict(task='Crea la tabella `libri` (`id` chiave primaria, `titolo` obbligatorio, `pagine` intero **maggiore di 0**, `autore_id` che fa riferimento ad `autori(id)`) e inserisci `Bit e magia` (120 pagine, di Ada).',
        tests=[('chiave esterna verso autori', "SELECT COUNT(*) = 1 FROM pragma_foreign_key_list('libri') WHERE \"table\" = 'autori';"),
               ('controllo sulle pagine', "SELECT sql LIKE '%CHECK%' FROM sqlite_master WHERE name = 'libri';"),
               ('il libro di Ada', "SELECT COUNT(*) = 1 FROM libri AS l JOIN autori AS a ON a.id = l.autore_id WHERE a.nome = 'Ada' AND l.titolo = 'Bit e magia' AND l.pagine = 120;")],
        hints=['`pagine INTEGER CHECK (pagine > 0)` e `autore_id INTEGER REFERENCES autori(id)`', "Ada ha id 1: `INSERT INTO libri (titolo, pagine, autore_id) VALUES ('Bit e magia', 120, 1);`"]),
   dict(task='Crea l\'indice `idx_libri_autore` su `libri(autore_id)` e la vista `catalogo` con `titolo` e `autore` (il nome).',
        tests=[('indice creato', "SELECT COUNT(*) = 1 FROM pragma_index_list('libri') WHERE name = 'idx_libri_autore';"),
               ('vista catalogo', "SELECT COUNT(*) = 1 FROM catalogo WHERE titolo = 'Bit e magia' AND autore = 'Ada';")],
        hints=['`CREATE INDEX idx_libri_autore ON libri(autore_id);`', '`CREATE VIEW catalogo AS SELECT l.titolo, a.nome AS autore FROM libri AS l JOIN autori AS a ON a.id = l.autore_id;`']),
  ]))

# ---------------------------------------------------------------- 10
section('SQL da esperti', 'funzioni finestra, PARTITION BY, classifiche, ricorsione, UPSERT', 's10', [
 dict(id='01-row-number', title='Numerare le righe: ROW_NUMBER', type='code', data=EROI,
  expl="""Le **funzioni finestra** calcolano un valore per ogni riga guardando anche le altre, **senza** raggrupparle. `ROW_NUMBER()` numera le righe in un ordine:

```sql
SELECT nome, oro, ROW_NUMBER() OVER (ORDER BY oro DESC) AS posizione
FROM eroi;
```

`OVER (ORDER BY …)` dice in che ordine contare.""",
  ex="SELECT nome, ROW_NUMBER() OVER (ORDER BY nome) AS n FROM eroi;",
  task="Mostra `nome`, `livello` e `posto`: la posizione in classifica per livello **decrescente** (a parità, per nome). Ordina il risultato per `posto`.",
  sol="SELECT nome, livello, ROW_NUMBER() OVER (ORDER BY livello DESC, nome) AS posto FROM eroi ORDER BY posto;", cols=['nome', 'livello', 'posto'], ordered=True,
  hints=['`ROW_NUMBER() OVER (ORDER BY livello DESC, nome) AS posto`', 'Alla fine `ORDER BY posto`.']),
 dict(id='02-rank', title='Pari merito: RANK e DENSE_RANK', type='predict', data="CREATE TABLE punteggi (nome TEXT, punti INTEGER);\nINSERT INTO punteggi VALUES ('Ada', 90), ('Bob', 70), ('Cid', 90), ('Dea', 50);",
  expl="""Con i pari merito `ROW_NUMBER` dà comunque numeri diversi. Invece:
- `RANK()` → stesso numero ai pari merito, poi **salta** (1, 1, 3…)
- `DENSE_RANK()` → stesso numero, **senza** salti (1, 1, 2…)""",
  ex="SELECT nome, RANK() OVER (ORDER BY punti DESC) AS r FROM punteggi;",
  task="Prevedi la tabella restituita dalla query e compilala nell'editor (nomi delle colonne nella prima riga, poi i valori).",
  code="""SELECT nome, punti,
  RANK() OVER (ORDER BY punti DESC) AS r,
  DENSE_RANK() OVER (ORDER BY punti DESC) AS d
FROM punteggi
ORDER BY punti DESC, nome;""",
  hints=['Ada e Cid hanno 90: entrambi r = 1 e d = 1.', '`RANK` poi salta a 3; `DENSE_RANK` passa a 2.']),
 dict(id='03-partition', title='Una classifica per gruppo: PARTITION BY', type='code', data=EROI,
  expl="""`PARTITION BY` divide le righe in gruppi e la funzione finestra **riparte da capo** in ogni gruppo:

```sql
SELECT classe, nome, oro,
  RANK() OVER (PARTITION BY classe ORDER BY oro DESC) AS pos
FROM eroi;
```

Ogni classe ha la sua classifica. Funziona anche con gli aggregati: `SUM(oro) OVER (PARTITION BY classe)`.""",
  ex="SELECT nome, classe, SUM(oro) OVER (PARTITION BY classe) AS oro_classe FROM eroi;",
  task="Trova l'eroe **più ricco di ogni classe**: mostra `classe`, `nome` e `oro`, usando `ROW_NUMBER() OVER (PARTITION BY classe ORDER BY oro DESC)` in una sottoquery o `WITH`.",
  sol="WITH r AS (SELECT classe, nome, oro, ROW_NUMBER() OVER (PARTITION BY classe ORDER BY oro DESC) AS pos FROM eroi) SELECT classe, nome, oro FROM r WHERE pos = 1;", cols=['classe', 'nome', 'oro'], ordered=False,
  hints=['Numera gli eroi dentro ogni classe, dal più ricco.', 'Poi tieni solo `pos = 1` (non puoi usare una funzione finestra direttamente in `WHERE`).']),
 dict(id='04-ricorsione', title='Query ricorsive', type='code', data=DIPENDENTI,
  expl="""Un `WITH RECURSIVE` può richiamare **sé stesso**: serve per gerarchie (chi è capo di chi) o per generare sequenze.

```sql
WITH RECURSIVE conta(n) AS (
  SELECT 1               -- punto di partenza
  UNION ALL
  SELECT n + 1 FROM conta WHERE n < 5   -- passo successivo
)
SELECT n FROM conta;     -- 1, 2, 3, 4, 5
```""",
  ex="WITH RECURSIVE pari(n) AS (SELECT 0 UNION ALL SELECT n + 2 FROM pari WHERE n < 10) SELECT n FROM pari;",
  task="Trova **tutti i sottoposti** (diretti e indiretti) di **Nina** (id 3): mostra il loro `nome`.",
  sol="WITH RECURSIVE sotto(id, nome) AS (SELECT id, nome FROM dipendenti WHERE capo_id = 3 UNION ALL SELECT d.id, d.nome FROM dipendenti AS d JOIN sotto AS s ON d.capo_id = s.id) SELECT nome FROM sotto;", cols=['nome'], ordered=False,
  hints=['Punto di partenza: chi ha `capo_id = 3`. Passo: chi ha come capo qualcuno già trovato.', '`… UNION ALL SELECT d.id, d.nome FROM dipendenti AS d JOIN sotto AS s ON d.capo_id = s.id`']),
 dict(id='05-upsert', title='Inserire o aggiornare: UPSERT', type='code', data="CREATE TABLE scorte (articolo TEXT PRIMARY KEY, quantita INTEGER);\nINSERT INTO scorte VALUES ('frecce', 20), ('pozioni', 3);",
  expl="""Se inserisci una riga con una chiave che **esiste già** ottieni un errore. Con `ON CONFLICT … DO UPDATE` (detto UPSERT) la riga esistente viene **aggiornata** invece:

```sql
INSERT INTO scorte VALUES ('frecce', 10)
ON CONFLICT(articolo) DO UPDATE SET quantita = quantita + excluded.quantita;
```

`excluded` è la riga che volevi inserire.""",
  ex="INSERT INTO scorte VALUES ('corde', 5) ON CONFLICT(articolo) DO UPDATE SET quantita = excluded.quantita;",
  task="Arrivano **5 pozioni** e **2 mappe**: con un UPSERT aggiungi le quantità a quelle esistenti (o crea l'articolo se manca).",
  sol="INSERT INTO scorte VALUES ('pozioni', 5), ('mappe', 2) ON CONFLICT(articolo) DO UPDATE SET quantita = quantita + excluded.quantita;",
  tests=[('pozioni 8', "SELECT quantita = 8 FROM scorte WHERE articolo = 'pozioni';"),
         ('mappe 2', "SELECT quantita = 2 FROM scorte WHERE articolo = 'mappe';"),
         ('frecce invariate', "SELECT quantita = 20 FROM scorte WHERE articolo = 'frecce';")],
  hints=["`INSERT INTO scorte VALUES ('pozioni', 5), ('mappe', 2)`", '`ON CONFLICT(articolo) DO UPDATE SET quantita = quantita + excluded.quantita;`']),
], dict(title='Boss: il Re Spettro dei dati', data=DIPENDENTI,
  expl="L'ultimo boss conosce ogni trucco. Crea tre viste (`CREATE VIEW nome AS …;`) con funzioni finestra e ricorsione.",
  phases=[
   dict(view='classifica_reparti', task='Vista `classifica_reparti`: `reparto`, `nome`, `stipendio` e `pos` (posizione per stipendio decrescente **dentro il reparto**, con `RANK`).',
        sol='SELECT reparto, nome, stipendio, RANK() OVER (PARTITION BY reparto ORDER BY stipendio DESC) AS pos FROM dipendenti', cols=['reparto', 'nome', 'stipendio', 'pos'], ordered=False,
        hints=['`RANK() OVER (PARTITION BY reparto ORDER BY stipendio DESC) AS pos`', 'Nessun `WHERE`: tutti i dipendenti.']),
   dict(view='sopra_media_reparto', task='Vista `sopra_media_reparto`: `nome` e `reparto` di chi guadagna **più della media del proprio reparto** (usa `AVG(stipendio) OVER (PARTITION BY reparto)`).',
        sol='SELECT nome, reparto FROM (SELECT nome, reparto, stipendio, AVG(stipendio) OVER (PARTITION BY reparto) AS media FROM dipendenti) AS t WHERE stipendio > media', cols=['nome', 'reparto'], ordered=False,
        hints=['Calcola la media del reparto in una sottoquery o in un `WITH`.', 'Poi `WHERE stipendio > media`.']),
   dict(view='catena', task='Vista `catena`: con `WITH RECURSIVE`, la catena dei capi di **Sam** (id 8) fino in cima: `nome` e `livello` (0 per Sam, 1 per il suo capo, …).',
        sol='WITH RECURSIVE su(id, nome, capo_id, livello) AS (SELECT id, nome, capo_id, 0 FROM dipendenti WHERE id = 8 UNION ALL SELECT d.id, d.nome, d.capo_id, s.livello + 1 FROM dipendenti AS d JOIN su AS s ON d.id = s.capo_id) SELECT nome, livello FROM su', cols=['nome', 'livello'], ordered=False,
        hints=['Parti da Sam con livello 0; il passo trova il capo: `d.id = s.capo_id`.', '`SELECT d.id, d.nome, d.capo_id, s.livello + 1 FROM dipendenti AS d JOIN su AS s ON d.id = s.capo_id`']),
  ]))

# soluzioni complete dei boss che non usano viste
BOSS_SOLUTIONS = {
 's8': """INSERT INTO prodotti (nome, categoria, prezzo) VALUES ('elmo', 'armi', 30);
INSERT INTO ordini (cliente_id, prodotto_id, quantita, giorno) VALUES (4, 6, 2, '2026-01-15');
UPDATE prodotti SET prezzo = ROUND(prezzo * 0.9) WHERE categoria = 'armi';
DELETE FROM ordini WHERE quantita > 5;
DELETE FROM clienti WHERE id NOT IN (SELECT cliente_id FROM ordini);""",
 's9': """CREATE TABLE autori (id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE);
INSERT INTO autori (nome) VALUES ('Ada'), ('Linus');
CREATE TABLE libri (id INTEGER PRIMARY KEY, titolo TEXT NOT NULL, pagine INTEGER CHECK (pagine > 0), autore_id INTEGER REFERENCES autori(id));
INSERT INTO libri (titolo, pagine, autore_id) VALUES ('Bit e magia', 120, 1);
CREATE INDEX idx_libri_autore ON libri(autore_id);
CREATE VIEW catalogo AS SELECT l.titolo, a.nome AS autore FROM libri AS l JOIN autori AS a ON a.id = l.autore_id;""",
}
