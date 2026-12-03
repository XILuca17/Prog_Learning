# Corso di Python: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'python'
COMMENT = '# scrivi qui'
S = []


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def P(id, title, expl, ex, code, hints):
    return dict(id=id, title=title, type='predict', expl=expl, ex=ex, code=code, hints=hints)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


# ------------------------------------------------------------ 1
sec('Primi passi', 'print, testo e numeri, variabili, operazioni, f-string', [
 L('01-print', 'Stampare con print',
   """`print(...)` mostra un messaggio sullo schermo. Il **testo** va tra virgolette:

```python
print("Ciao!")
```

Ogni `print` va a capo da solo. Puoi usare virgolette doppie `"…"` o singole `'…'`.""",
   'print("Benvenuto in PixelCode")\nprint(\'Si parte!\')',
   'Scrivi un programma che stampi esattamente la riga `Ciao, mondo!`',
   'print("Ciao, mondo!")',
   'check("stampa Ciao, mondo!", OUTPUT.strip() == "Ciao, mondo!", "atteso: Ciao, mondo!")',
   ['Il testo va tra virgolette dentro le parentesi.', 'Attenzione a maiuscole, virgola e punto esclamativo: `print("Ciao, mondo!")`']),
 L('02-numeri', 'Testo e numeri',
   """Python distingue il **testo** (stringhe, tra virgolette) dai **numeri** (senza virgolette):

```python
print(7 + 3)      # 10: è un calcolo
print("7 + 3")    # 7 + 3: è solo testo
```

`print` può stampare più cose separate da virgole: le mette sulla stessa riga con uno spazio in mezzo.""",
   'print("Punti:", 40 + 2)',
   'Stampa su una sola riga il testo `Risultato:` seguito dal **calcolo** di `12 * 8` (deve uscire `Risultato: 96`).',
   'print("Risultato:", 12 * 8)',
   'check("stampa Risultato: 96", OUTPUT.strip() == "Risultato: 96", "atteso: Risultato: 96")',
   ['Due argomenti per `print`: il testo e il calcolo, separati da una virgola.', '`print("Risultato:", 12 * 8)`']),
 L('03-variabili', 'Variabili',
   """Una **variabile** è una scatola con un nome che contiene un valore. Si crea con `=`:

```python
vite = 3
nome = "Pixel"
print(nome, vite)
```

Il nome va a sinistra, il valore a destra. Usa nomi chiari, in minuscolo, senza spazi (`punti_totali`).""",
   'oro = 50\nprint(oro)',
   'Crea la variabile `eroe` con il valore `"Ada"` e la variabile `livello` con il valore `5`.',
   'eroe = "Ada"\nlivello = 5',
   'eq("eroe", eroe, "Ada")\neq("livello", livello, 5)',
   ['Una variabile per riga: `nome = valore`.', 'Il testo tra virgolette, il numero senza: `eroe = "Ada"`, `livello = 5`.']),
 L('04-riassegnare', 'Cambiare il valore',
   """Una variabile può cambiare valore. A destra dell'`=` puoi usare il suo valore **attuale**:

```python
vite = 3
vite = vite - 1   # ora vale 2
```

Scorciatoie: `vite -= 1`, `punti += 10`, `danno *= 2`.""",
   'punti = 10\npunti += 5\nprint(punti)  # 15',
   'Parti da `monete = 20`. Poi **aggiungi 15** monete e infine **raddoppia** il totale, aggiornando sempre la stessa variabile.',
   'monete = 20\nmonete += 15\nmonete *= 2',
   'eq("monete finali", monete, 70)',
   ['Prima `monete += 15` (fa 35), poi `monete *= 2`.', 'Alla fine `monete` deve valere 70.']),
 L('05-operatori', 'Divisione intera e resto',
   """Oltre a `+ - * /` Python ha:

| Operatore | Significato | Esempio |
|---|---|---|
| `/` | divisione (con la virgola) | `7 / 2` → `3.5` |
| `//` | divisione intera | `7 // 2` → `3` |
| `%` | resto | `7 % 2` → `1` |
| `**` | potenza | `2 ** 3` → `8` |""",
   'print(17 // 5, 17 % 5)  # 3 2',
   '`100` minuti: calcola le ore piene nella variabile `ore` e i minuti avanzati nella variabile `minuti`, usando `//` e `%`.',
   'tot = 100\nore = tot // 60\nminuti = tot % 60',
   'eq("ore", ore, 1)\neq("minuti", minuti, 40)',
   ['Un\'ora ha 60 minuti.', '`ore = 100 // 60` e `minuti = 100 % 60`']),
 L('06-fstring', 'Mettere valori nel testo: f-string',
   """Per mettere una variabile dentro un testo si usa la **f-string**: una `f` prima delle virgolette e la variabile tra **graffe**:

```python
nome = "Ada"
livello = 7
print(f"{nome} è al livello {livello}")
```

Dentro le graffe puoi anche fare calcoli: `{livello + 1}`.""",
   'oro = 30\nprint(f"Hai {oro} monete, il doppio sarebbe {oro * 2}")',
   'Con `eroe = "Luna"` e `livello = 4`, stampa esattamente `Luna è al livello 4, prossimo: 5` usando una f-string.',
   'eroe = "Luna"\nlivello = 4\nprint(f"{eroe} è al livello {livello}, prossimo: {livello + 1}")',
   'check("frase giusta", OUTPUT.strip() == "Luna è al livello 4, prossimo: 5", "atteso: Luna è al livello 4, prossimo: 5")',
   ['`print(f"... {variabile} ...")`', 'Il livello successivo è `{livello + 1}`.']),
], dict(title='Boss: il negozio di pozioni',
  expl='Il primo boss controlla i conti della bottega. Scrivi tutto nello stesso editor, una fase dopo l\'altra.',
  phases=[
   dict(task='Crea le variabili `prezzo = 12` e `quantita = 5`, poi la variabile `totale` con il loro prodotto.',
        tests='eq("totale", totale, 60)', hints=['`totale = prezzo * quantita`', 'Le variabili si definiscono prima di usarle.']),
   dict(task='Il cliente paga con `pagato = 100`. Calcola il `resto`; poi quante monete da 20 (`monete20`, divisione intera) e quanto avanza (`avanzo`, resto).',
        tests='eq("resto", resto, 40)\neq("monete da 20", monete20, 2)\neq("avanzo", avanzo, 0)', hints=['`resto = pagato - totale`', '`monete20 = resto // 20` e `avanzo = resto % 20`']),
   dict(task='Stampa lo scontrino esattamente così: `5 pozioni x 12 = 60, resto 40`, usando una f-string.',
        tests='check("scontrino", "5 pozioni x 12 = 60, resto 40" in OUTPUT, "atteso: 5 pozioni x 12 = 60, resto 40")', hints=['`print(f"{quantita} pozioni x {prezzo} = {totale}, resto {resto}")`', 'Controlla spazi e virgola.']),
  ],
  sol='prezzo = 12\nquantita = 5\ntotale = prezzo * quantita\npagato = 100\nresto = pagato - totale\nmonete20 = resto // 20\navanzo = resto % 20\nprint(f"{quantita} pozioni x {prezzo} = {totale}, resto {resto}")'))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'vero e falso, confronti, if, else, elif, and/or/not', [
 L('01-bool', 'Vero o falso',
   """Un **confronto** produce `True` (vero) o `False` (falso):

| | |
|---|---|
| `==` uguale | `!=` diverso |
| `<` `>` | minore, maggiore |
| `<=` `>=` | minore o uguale, maggiore o uguale |

Attenzione: `=` assegna, `==` confronta!""",
   'print(5 > 3)    # True\nprint(2 == 3)   # False',
   'Con `vite = 0`, crea la variabile `sconfitto` che vale `True` se le vite sono uguali a 0 (usa un confronto, non scrivere True a mano).',
   'vite = 0\nsconfitto = vite == 0',
   'eq("sconfitto", sconfitto, True)\nvite = 2\neq("confronto (prova)", vite == 0, False)',
   ['Il confronto di uguaglianza è `==`.', '`sconfitto = vite == 0`']),
 L('02-if', 'Se... allora: if',
   """`if` esegue un blocco **solo se** la condizione è vera. Il blocco va **rientrato** di 4 spazi e la riga dell'`if` finisce con i **due punti**:

```python
if oro >= 100:
    print("Sei ricco!")
```""",
   'vita = 5\nif vita < 10:\n    print("Attento!")',
   'Con `punti = 120`, stampa `Livello superato!` **solo se** i punti sono almeno 100.',
   'punti = 120\nif punti >= 100:\n    print("Livello superato!")',
   'check("stampa il messaggio", "Livello superato!" in OUTPUT)',
   ['La condizione è `punti >= 100`.', 'Non dimenticare i due punti e il rientro.']),
 L('03-else', 'Altrimenti: else',
   """`else` indica cosa fare quando la condizione è **falsa**:

```python
if eta >= 18:
    print("maggiorenne")
else:
    print("minorenne")
```

Viene eseguito **uno solo** dei due blocchi.""",
   'n = 7\nif n % 2 == 0:\n    print("pari")\nelse:\n    print("dispari")',
   'Scrivi la funzione `parita(n)` che restituisce `"pari"` o `"dispari"`. (Una funzione si scrive con `def` e restituisce con `return`: la vedrai bene più avanti.)',
   'def parita(n):\n    if n % 2 == 0:\n        return "pari"\n    else:\n        return "dispari"',
   'eq("4", parita(4), "pari")\neq("7", parita(7), "dispari")\neq("0", parita(0), "pari")',
   ['Un numero è pari se il resto della divisione per 2 è 0: `n % 2 == 0`.', 'Nei due blocchi usa `return "pari"` e `return "dispari"`.'],
   start='def parita(n):\n    # scrivi qui\n    pass\n'),
 L('04-elif', 'Più casi: elif',
   """`elif` ("altrimenti se") aggiunge altri casi. Si controllano **in ordine**: vince il primo vero.

```python
if voto >= 9:
    giudizio = "ottimo"
elif voto >= 6:
    giudizio = "sufficiente"
else:
    giudizio = "insufficiente"
```""",
   'temp = 18\nif temp > 25:\n    print("caldo")\nelif temp > 15:\n    print("mite")\nelse:\n    print("freddo")',
   'Completa `rango(punti)`: `"oro"` se i punti sono almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   'def rango(punti):\n    if punti >= 90:\n        return "oro"\n    elif punti >= 70:\n        return "argento"\n    elif punti >= 50:\n        return "bronzo"\n    else:\n        return "nessuno"',
   'eq("95", rango(95), "oro")\neq("70", rango(70), "argento")\neq("55", rango(55), "bronzo")\neq("10", rango(10), "nessuno")',
   ['Parti dalla soglia più alta.', 'Usa `if`, due `elif` e un `else`.'], start='def rango(punti):\n    # scrivi qui\n    pass\n'),
 L('05-and-or', 'Combinare condizioni: and, or, not',
   """- `a and b` è vero se **entrambe** sono vere
- `a or b` è vero se **almeno una** è vera
- `not a` rovescia: vero diventa falso

```python
if oro >= 50 and livello >= 3:
    print("Puoi comprare la spada")
```""",
   'pioggia = False\nombrello = True\nprint(not pioggia or ombrello)  # True',
   'Completa `puo_entrare(eta, biglietto)`: restituisce `True` se l\'età è almeno 12 **e** c\'è il biglietto (`biglietto` è `True`/`False`), oppure se l\'età è almeno 65 (gli anziani entrano gratis).',
   'def puo_entrare(eta, biglietto):\n    return (eta >= 12 and biglietto) or eta >= 65',
   'eq("ragazzo con biglietto", puo_entrare(14, True), True)\neq("ragazzo senza", puo_entrare(14, False), False)\neq("bambino", puo_entrare(8, True), False)\neq("anziano senza biglietto", puo_entrare(70, False), True)',
   ['Due casi uniti da `or`; il primo è a sua volta un `and`.', '`return (eta >= 12 and biglietto) or eta >= 65`'], start='def puo_entrare(eta, biglietto):\n    # scrivi qui\n    pass\n'),
 P('06-prevedi', 'Leggere le condizioni',
   'Leggere il codice "a mano" è un\'abilità fondamentale: segui le condizioni dall\'alto verso il basso e ricorda che con `if/elif/else` viene eseguito **un solo** ramo.',
   'x = 3\nif x > 2:\n    print("grande")',
   'livello = 8\noro = 40\nif livello > 10:\n    print("veterano")\nelif livello > 5 and oro > 50:\n    print("ricco")\nelif livello > 5:\n    print("esperto")\nelse:\n    print("novizio")\nif not oro > 100:\n    print("risparmia")',
   ['Il primo `if` è falso; nel secondo ramo serve anche `oro > 50`.', 'Il secondo `if` è indipendente dal primo blocco.']),
], dict(title='Boss: il guardiano del ponte',
  expl='Il guardiano fa passare solo chi supera le sue regole. Scrivi le tre funzioni una sotto l\'altra.',
  phases=[
   dict(task='Scrivi `pedaggio(eta)`: 0 monete sotto i 10 anni, 5 dai 10 ai 64 anni, 2 dai 65 in su.',
        tests='eq("bambino", pedaggio(6), 0)\neq("adulto", pedaggio(30), 5)\neq("10 anni", pedaggio(10), 5)\neq("anziano", pedaggio(70), 2)', hints=['`if eta < 10: return 0`', 'Poi `elif eta < 65: return 5` ed `else: return 2`.']),
   dict(task='Scrivi `puo_passare(eta, monete)`: vero se le monete bastano a pagare il pedaggio (usa la funzione `pedaggio`).',
        tests='eq("bastano", puo_passare(30, 5), True)\neq("non bastano", puo_passare(30, 4), False)\neq("gratis", puo_passare(5, 0), True)', hints=['Confronta `monete >= pedaggio(eta)`.', '`return monete >= pedaggio(eta)`']),
   dict(task='Scrivi `messaggio(eta, monete)`: `"Passa pure"` se può passare, `"Ti mancano N monete"` altrimenti (con N calcolato).',
        tests='eq("passa", messaggio(30, 9), "Passa pure")\neq("mancano", messaggio(30, 2), "Ti mancano 3 monete")', hints=['Usa `if puo_passare(...)`.', '`return f"Ti mancano {pedaggio(eta) - monete} monete"`']),
  ],
  sol='def pedaggio(eta):\n    if eta < 10:\n        return 0\n    elif eta < 65:\n        return 5\n    else:\n        return 2\n\n\ndef puo_passare(eta, monete):\n    return monete >= pedaggio(eta)\n\n\ndef messaggio(eta, monete):\n    if puo_passare(eta, monete):\n        return "Passa pure"\n    return f"Ti mancano {pedaggio(eta) - monete} monete"'))

# ------------------------------------------------------------ 3
sec('Ripetere con i cicli', 'for e range, contatori, accumulatori, while, break, cicli annidati', [
 L('01-for-range', 'Ripetere N volte: for e range',
   """`for i in range(n):` ripete il blocco **n volte**; `i` vale 0, 1, 2, … fino a `n - 1`:

```python
for i in range(3):
    print("giro", i)   # giro 0, giro 1, giro 2
```""",
   'for i in range(4):\n    print("*")',
   'Stampa i numeri da 0 a 4, uno per riga, usando `for` e `range`.',
   'for i in range(5):\n    print(i)',
   'check("da 0 a 4", OUTPUT.split() == ["0", "1", "2", "3", "4"], "attesi i numeri 0 1 2 3 4 uno per riga")',
   ['`range(5)` produce 0, 1, 2, 3, 4.', '`for i in range(5): print(i)` (su due righe, con il rientro).']),
 L('02-range-passo', 'Inizio, fine e passo',
   """`range` accetta fino a tre numeri: `range(inizio, fine, passo)`. La **fine è esclusa**:

```python
range(1, 6)        # 1 2 3 4 5
range(0, 10, 2)    # 0 2 4 6 8
range(5, 0, -1)    # 5 4 3 2 1
```""",
   'for n in range(10, 31, 10):\n    print(n)   # 10 20 30',
   'Stampa il conto alla rovescia `10 8 6 4 2`, un numero per riga, usando `range` con il passo.',
   'for n in range(10, 0, -2):\n    print(n)',
   'check("10 8 6 4 2", OUTPUT.split() == ["10", "8", "6", "4", "2"], "attesi 10 8 6 4 2")',
   ['Il passo è negativo: si scende di 2.', '`range(10, 0, -2)`: la fine (0) è esclusa.']),
 L('03-accumulatore', 'Sommare in un ciclo',
   """Per calcolare un totale si usa un **accumulatore**: una variabile che parte da 0 e cresce a ogni giro.

```python
totale = 0
for n in range(1, 4):
    totale += n
print(totale)   # 6
```""",
   'prodotto = 1\nfor n in range(1, 5):\n    prodotto *= n\nprint(prodotto)  # 24',
   'Completa `somma_fino(n)`: restituisce la somma dei numeri da 1 a n (compreso), usando un ciclo.',
   'def somma_fino(n):\n    totale = 0\n    for i in range(1, n + 1):\n        totale += i\n    return totale',
   'eq("fino a 4", somma_fino(4), 10)\neq("fino a 100", somma_fino(100), 5050)\neq("fino a 0", somma_fino(0), 0)',
   ['Parti da `totale = 0`.', 'Il ciclo è `for i in range(1, n + 1)`, poi `return totale` fuori dal ciclo.'], start='def somma_fino(n):\n    # scrivi qui\n    pass\n'),
 L('04-while', 'Finché è vero: while',
   """`while condizione:` ripete il blocco **finché** la condizione è vera. Qualcosa nel blocco deve cambiare, altrimenti il ciclo non finisce mai!

```python
vite = 3
while vite > 0:
    print("Ancora", vite)
    vite -= 1
```""",
   'n = 1\nwhile n < 100:\n    n *= 2\nprint(n)  # 128',
   'Completa `anni_per_raddoppio(soldi)`: ogni anno i soldi crescono del 10% (`soldi *= 1.1`). Restituisci quanti anni servono perché diventino **almeno il doppio** di quelli iniziali.',
   'def anni_per_raddoppio(soldi):\n    obiettivo = soldi * 2\n    anni = 0\n    while soldi < obiettivo:\n        soldi *= 1.1\n        anni += 1\n    return anni',
   'eq("da 100", anni_per_raddoppio(100), 8)\neq("da 1", anni_per_raddoppio(1), 8)',
   ['Salva l\'obiettivo prima del ciclo: `obiettivo = soldi * 2`.', 'Nel `while` aumenta i soldi e conta gli anni.'], start='def anni_per_raddoppio(soldi):\n    # scrivi qui\n    pass\n'),
 L('05-break-continue', 'Uscire o saltare: break e continue',
   """- `break` **esce** subito dal ciclo
- `continue` **salta** al giro successivo

```python
for n in range(10):
    if n == 5:
        break        # si ferma a 5
    if n % 2 == 0:
        continue     # salta i pari
    print(n)         # 1 3
```""",
   'for n in range(1, 100):\n    if n * n > 50:\n        print(n)\n        break',
   'Completa `primo_multiplo(numeri, k)`: restituisce il primo numero della lista che è multiplo di `k`, oppure `None` se non c\'è. Usa un ciclo e fermati appena lo trovi.',
   'def primo_multiplo(numeri, k):\n    trovato = None\n    for n in numeri:\n        if n % k == 0:\n            trovato = n\n            break\n    return trovato',
   'eq("multiplo di 7", primo_multiplo([3, 14, 21], 7), 14)\neq("nessuno", primo_multiplo([1, 2, 4], 3), None)',
   ['Puoi anche fare `return n` direttamente dentro il ciclo.', 'Dopo il ciclo restituisci `None`.'], start='def primo_multiplo(numeri, k):\n    # scrivi qui\n    pass\n'),
 L('06-annidati', 'Un ciclo dentro l\'altro',
   """Un ciclo può contenerne un altro: per **ogni** giro di quello esterno, quello interno fa **tutti** i suoi giri.

```python
for riga in range(2):
    for colonna in range(3):
        print(riga, colonna)
```

Stampa 2 × 3 = 6 coppie.""",
   'for i in range(1, 4):\n    print("*" * i)',
   'Completa `tabellina(n)`: restituisce una lista con i prodotti `i * j` per `i` e `j` da 1 a n (prima tutti quelli con i = 1, poi i = 2, …). Per aggiungere a una lista: `lista.append(valore)`.',
   'def tabellina(n):\n    risultati = []\n    for i in range(1, n + 1):\n        for j in range(1, n + 1):\n            risultati.append(i * j)\n    return risultati',
   'eq("n = 2", tabellina(2), [1, 2, 2, 4])\neq("n = 3 (lunghezza)", len(tabellina(3)), 9)\neq("ultimo", tabellina(3)[-1], 9)',
   ['Parti da `risultati = []`.', 'Due `for` annidati, poi `risultati.append(i * j)`.'], start='def tabellina(n):\n    # scrivi qui\n    pass\n'),
], dict(title='Boss: la torre dei cento piani',
  expl='Il boss abita in cima a una torre. Ogni fase richiede un ciclo diverso.',
  phases=[
   dict(task='Scrivi `pari_fino(n)`: la lista dei numeri pari da 2 a n compreso.',
        tests='eq("fino a 10", pari_fino(10), [2, 4, 6, 8, 10])\neq("fino a 1", pari_fino(1), [])', hints=['`range(2, n + 1, 2)`', 'Puoi usare un ciclo con `append` oppure `list(range(...))`.']),
   dict(task='Scrivi `scale(piani)`: quante scale servono se ogni scala fa salire di 3 piani (l\'ultima può salirne di meno). Usa un `while`.',
        tests='eq("10 piani", scale(10), 4)\neq("9 piani", scale(9), 3)\neq("0 piani", scale(0), 0)', hints=['Parti da `saliti = 0` e `n = 0`.', '`while saliti < piani: saliti += 3; n += 1`']),
   dict(task='Scrivi `quadrato(n)`: una stringa di n righe con n `#` ciascuna, separate da `\\n` (senza a capo finale).',
        tests='eq("2", quadrato(2), "##\\n##")\neq("3", quadrato(3).count("#"), 9)', hints=['Costruisci una lista di righe `"#" * n`.', '`"\\n".join(righe)` unisce le righe.']),
  ],
  sol='def pari_fino(n):\n    return list(range(2, n + 1, 2))\n\n\ndef scale(piani):\n    saliti = 0\n    n = 0\n    while saliti < piani:\n        saliti += 3\n        n += 1\n    return n\n\n\ndef quadrato(n):\n    righe = []\n    for _ in range(n):\n        righe.append("#" * n)\n    return "\\n".join(righe)'))

# ------------------------------------------------------------ 4
sec('Funzioni', 'def, parametri, return, valori predefiniti, più risultati, funzioni che usano funzioni', [
 L('01-def', 'Definire una funzione',
   """Una **funzione** è un pezzo di codice con un nome, da usare quando serve. Si definisce con `def` e si **chiama** con le parentesi:

```python
def saluta():
    print("Ciao!")

saluta()   # stampa Ciao!
saluta()   # di nuovo
```""",
   'def urla():\n    print("AAAH!")\n\nurla()',
   'Definisci la funzione `fanfara()` che stampa `Ta-da!`, poi **chiamala due volte**.',
   'def fanfara():\n    print("Ta-da!")\n\n\nfanfara()\nfanfara()',
   'check("fanfara definita", callable(globals().get("fanfara")))\ncheck("stampata due volte", OUTPUT.count("Ta-da!") == 2, "Ta-da! deve comparire 2 volte")',
   ['`def fanfara():` e nel blocco rientrato il `print`.', 'Poi, senza rientro, scrivi `fanfara()` due volte.']),
 L('02-parametri', 'Parametri',
   """I **parametri** sono i valori che passi alla funzione, scritti tra le parentesi:

```python
def saluta(nome):
    print(f"Ciao {nome}!")

saluta("Ada")   # Ciao Ada!
```

Con più parametri si separano con virgole: `def somma(a, b):`.""",
   'def ripeti(parola, volte):\n    print(parola * volte)\n\nripeti("ah", 3)',
   'Definisci `presenta(nome, classe)` che stampa `Sono Ada, la maga` (con i valori ricevuti). Poi chiamala con `"Ada"` e `"maga"`.',
   'def presenta(nome, classe):\n    print(f"Sono {nome}, la {classe}")\n\n\npresenta("Ada", "maga")',
   'check("stampa giusta", "Sono Ada, la maga" in OUTPUT, "atteso: Sono Ada, la maga")\nimport io, contextlib\nb = io.StringIO()\nwith contextlib.redirect_stdout(b):\n    presenta("Bob", "spia")\ncheck("usa i parametri", "Sono Bob, la spia" in b.getvalue(), "con Bob e spia deve stampare: Sono Bob, la spia")',
   ['Due parametri tra le parentesi: `def presenta(nome, classe):`', 'Usa una f-string: `f"Sono {nome}, la {classe}"`.']),
 L('03-return', 'Restituire un valore: return',
   """`print` **mostra** un valore; `return` lo **restituisce** a chi ha chiamato la funzione, che può usarlo:

```python
def doppio(n):
    return n * 2

x = doppio(5) + 1   # 11
```

Appena si esegue `return`, la funzione termina.""",
   'def area(base, altezza):\n    return base * altezza\n\nprint(area(3, 4))',
   'Definisci `media(a, b)` che **restituisce** la media dei due numeri.',
   'def media(a, b):\n    return (a + b) / 2',
   'eq("4 e 6", media(4, 6), 5)\neq("1 e 2", media(1, 2), 1.5)',
   ['Somma e dividi per 2, attenzione alle parentesi.', '`return (a + b) / 2`']),
 L('04-default', 'Valori predefiniti',
   """Un parametro può avere un **valore predefinito**: se chi chiama non lo passa, si usa quello.

```python
def saluta(nome, saluto="Ciao"):
    return f"{saluto} {nome}"

saluta("Ada")            # Ciao Ada
saluta("Ada", "Ehi")     # Ehi Ada
```""",
   'def potenza(base, esp=2):\n    return base ** esp\n\nprint(potenza(3), potenza(2, 5))',
   'Definisci `prezzo_finale(prezzo, sconto=0)`: restituisce il prezzo scontato della percentuale `sconto` (es. 20 = 20%).',
   'def prezzo_finale(prezzo, sconto=0):\n    return prezzo * (100 - sconto) / 100',
   'eq("senza sconto", prezzo_finale(50), 50)\neq("20%", prezzo_finale(50, 20), 40)',
   ['`sconto=0` nella definizione.', '`return prezzo * (100 - sconto) / 100`']),
 L('05-piu-valori', 'Restituire più valori',
   """Una funzione può restituire **più valori** separati da virgole (diventano una *tupla*). Chi la chiama può "spacchettarli":

```python
def min_max(a, b):
    if a < b:
        return a, b
    return b, a

piccolo, grande = min_max(8, 3)
```""",
   'def divisione(a, b):\n    return a // b, a % b\n\nq, r = divisione(17, 5)\nprint(q, r)',
   'Definisci `statistiche(numeri)` che restituisce **tre valori**: il minimo, il massimo e la somma della lista (puoi usare `min`, `max`, `sum`).',
   'def statistiche(numeri):\n    return min(numeri), max(numeri), sum(numeri)',
   'mn, mx, s = statistiche([4, 9, 1])\neq("minimo", mn, 1)\neq("massimo", mx, 9)\neq("somma", s, 14)',
   ['`min(lista)`, `max(lista)`, `sum(lista)`.', '`return min(numeri), max(numeri), sum(numeri)`']),
 L('06-composizione', 'Funzioni che usano altre funzioni',
   """Una funzione può chiamarne altre: così si spezza un problema grande in pezzi piccoli.

```python
def quadrato(x):
    return x * x

def somma_quadrati(a, b):
    return quadrato(a) + quadrato(b)
```""",
   'def iva(p):\n    return p * 0.22\n\ndef totale(p):\n    return p + iva(p)',
   'Definisci `ipotenusa(a, b)` usando la funzione `quadrato` già scritta: restituisce la radice di `a² + b²` (la radice quadrata è `** 0.5`).',
   'def quadrato(x):\n    return x * x\n\n\ndef ipotenusa(a, b):\n    return (quadrato(a) + quadrato(b)) ** 0.5',
   'eq("3 e 4", ipotenusa(3, 4), 5)\neq("5 e 12", ipotenusa(5, 12), 13)',
   ['Usa `quadrato(a) + quadrato(b)`.', 'Poi elevi alla 0.5: `(…) ** 0.5`.'], start='def quadrato(x):\n    return x * x\n\n\ndef ipotenusa(a, b):\n    # scrivi qui\n    pass\n'),
], dict(title='Boss: l\'alchimista delle formule',
  expl='L\'alchimista parla solo per funzioni. Scrivile una sotto l\'altra.',
  phases=[
   dict(task='Scrivi `celsius_a_fahrenheit(c)` (F = C × 9 / 5 + 32).',
        tests='eq("0 gradi", celsius_a_fahrenheit(0), 32)\neq("100 gradi", celsius_a_fahrenheit(100), 212)', hints=['`return c * 9 / 5 + 32`', 'È una sola riga.']),
   dict(task='Scrivi `descrivi(c, unita="C")`: restituisce `"20 C"` oppure, con `unita="F"`, la temperatura convertita: `"68.0 F"`.',
        tests='eq("celsius", descrivi(20), "20 C")\neq("fahrenheit", descrivi(20, "F"), "68.0 F")', hints=['Valore predefinito `unita="C"`.', 'Se `unita == "F"` usa `celsius_a_fahrenheit(c)`.']),
   dict(task='Scrivi `escursione(temperature)`: restituisce **due valori**, la temperatura minima e la massima della lista.',
        tests='eq("estremi", escursione([12, 30, 18]), (12, 30))', hints=['`return min(temperature), max(temperature)`', 'Due valori separati da virgola.']),
  ],
  sol='def celsius_a_fahrenheit(c):\n    return c * 9 / 5 + 32\n\n\ndef descrivi(c, unita="C"):\n    if unita == "F":\n        return f"{celsius_a_fahrenheit(c)} F"\n    return f"{c} C"\n\n\ndef escursione(temperature):\n    return min(temperature), max(temperature)'))

# ------------------------------------------------------------ 5
sec('Stringhe', 'indici, slicing, metodi, split e join, cercare, sostituire', [
 L('01-indici', 'Lettere e posizioni',
   """Una stringa è una sequenza di caratteri. Ogni carattere ha una **posizione** (indice) che parte da **0**:

```python
parola = "pixel"
parola[0]     # 'p'
parola[-1]    # 'l' (l'ultimo)
len(parola)   # 5
```""",
   'nome = "Ada"\nprint(nome[1], len(nome))',
   'Definisci `iniziale_e_finale(parola)` che restituisce una stringa con la **prima** e l\'**ultima** lettera (es. `"drago"` → `"do"`).',
   'def iniziale_e_finale(parola):\n    return parola[0] + parola[-1]',
   'eq("drago", iniziale_e_finale("drago"), "do")\neq("re", iniziale_e_finale("re"), "re")',
   ['`parola[0]` e `parola[-1]`.', 'Le stringhe si uniscono con `+`.']),
 L('02-slicing', 'Pezzi di stringa: slicing',
   """Con `[inizio:fine]` prendi un **pezzo** (la fine è esclusa):

```python
s = "programmare"
s[0:3]    # 'pro'
s[3:]     # 'grammare' (fino alla fine)
s[:4]     # 'prog'
s[::-1]   # 'erammargorp' (al contrario)
```""",
   'print("dragone"[:5])',
   'Definisci `codice(nome)`: le prime 3 lettere del nome seguite dalle ultime 2 (es. `"Leonardo"` → `"Leodo"`).',
   'def codice(nome):\n    return nome[:3] + nome[-2:]',
   'eq("Leonardo", codice("Leonardo"), "Leodo")\neq("Pixel", codice("Pixel"), "Pixel")',
   ['Le prime 3: `nome[:3]`.', 'Le ultime 2: `nome[-2:]`.']),
 L('03-metodi', 'Metodi delle stringhe',
   """Le stringhe hanno **metodi**, funzioni che si chiamano con il punto:

```python
"  Ciao  ".strip()     # 'Ciao' (toglie gli spazi ai lati)
"ciao".upper()         # 'CIAO'
"CIAO".lower()         # 'ciao'
"ciao mondo".title()   # 'Ciao Mondo'
```

Non modificano la stringa: ne restituiscono una nuova.""",
   'print("  drago rosso ".strip().title())',
   'Definisci `pulisci(nome)`: toglie gli spazi ai lati e mette in maiuscolo solo l\'iniziale di ogni parola (`"  ada lovelace "` → `"Ada Lovelace"`).',
   'def pulisci(nome):\n    return nome.strip().title()',
   'eq("ada lovelace", pulisci("  ada lovelace "), "Ada Lovelace")\neq("già pulito", pulisci("Bob"), "Bob")',
   ['I metodi si possono concatenare: `nome.strip().title()`.', 'Ricordati il `return`.']),
 L('04-split-join', 'Spezzare e unire: split e join',
   """- `testo.split()` spezza in una **lista** di parole (`split(",")` usa la virgola come separatore)
- `"-".join(lista)` fa il contrario: unisce gli elementi con il separatore

```python
"a b c".split()         # ['a', 'b', 'c']
", ".join(["x", "y"])   # 'x, y'
```""",
   'parole = "il gatto nero".split()\nprint(len(parole), "_".join(parole))',
   'Definisci `slug(titolo)`: tutto in minuscolo e le parole unite da trattini (`"Il Drago Rosso"` → `"il-drago-rosso"`).',
   'def slug(titolo):\n    return "-".join(titolo.lower().split())',
   'eq("titolo", slug("Il Drago Rosso"), "il-drago-rosso")\neq("spazi doppi", slug("  Bit  Farm "), "bit-farm")',
   ['Prima `lower()`, poi `split()`.', '`"-".join(...)` unisce le parole.']),
 L('05-cercare', 'Cercare e contare',
   """- `"ago" in testo` → `True` se il testo contiene "ago"
- `testo.count("a")` → quante volte compare
- `testo.find("ago")` → la posizione, o `-1` se non c'è
- `testo.startswith("Ciao")`, `testo.endswith("!")`""",
   'frase = "banana"\nprint("nan" in frase, frase.count("a"), frase.find("n"))',
   'Definisci `vocali(testo)` che restituisce quante vocali (a, e, i, o, u, minuscole o maiuscole) contiene il testo.',
   'def vocali(testo):\n    n = 0\n    for c in testo.lower():\n        if c in "aeiou":\n            n += 1\n    return n',
   'eq("Pixel", vocali("Pixel"), 2)\neq("AEIOU", vocali("AEIOU"), 5)\neq("nessuna", vocali("brr"), 0)',
   ['Puoi scorrere i caratteri con `for c in testo:`.', '`c in "aeiou"` controlla se è una vocale (dopo `lower()`).']),
 L('06-replace', 'Sostituire: replace',
   """`testo.replace(vecchio, nuovo)` restituisce una copia con le sostituzioni:

```python
"ciao ciao".replace("ciao", "hey")   # 'hey hey'
```""",
   'print("1.000.000".replace(".", ""))',
   'Definisci `censura(frase, parola)`: sostituisce ogni occorrenza della parola con tanti `*` quante sono le sue lettere.',
   'def censura(frase, parola):\n    return frase.replace(parola, "*" * len(parola))',
   'eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***")\neq("niente", censura("tutto ok", "bug"), "tutto ok")',
   ['`"*" * len(parola)` crea gli asterischi.', '`frase.replace(parola, …)`']),
], dict(title='Boss: lo scriba delle pergamene',
  expl='Lo scriba corregge pergamene. Tre funzioni sulle stringhe, una sotto l\'altra.',
  phases=[
   dict(task='Scrivi `acronimo(frase)`: le iniziali maiuscole delle parole (`"portable network graphics"` → `"PNG"`).',
        tests='eq("PNG", acronimo("portable network graphics"), "PNG")\neq("spazi", acronimo("  ciao  mondo "), "CM")', hints=['`frase.split()` e poi la prima lettera di ogni parola.', '`"".join(p[0] for p in frase.split()).upper()`']),
   dict(task='Scrivi `palindroma(s)`: vera se la stringa, senza spazi e in minuscolo, si legge uguale al contrario.',
        tests='eq("anna", palindroma("Anna"), True)\neq("frase", palindroma("I topi non avevano nipoti"), True)\neq("no", palindroma("pixel"), False)', hints=['`pulita = s.replace(" ", "").lower()`', '`pulita == pulita[::-1]`']),
   dict(task='Scrivi `parola_piu_lunga(frase)`: la parola più lunga (a parità la prima).',
        tests='eq("lunga", parola_piu_lunga("il drago dormiva sereno"), "dormiva")\neq("parità", parola_piu_lunga("re su"), "re")', hints=['Scorri `frase.split()` tenendo la migliore.', 'Aggiorna solo se `len(p) > len(migliore)`.']),
  ],
  sol='def acronimo(frase):\n    return "".join(p[0] for p in frase.split()).upper()\n\n\ndef palindroma(s):\n    pulita = s.replace(" ", "").lower()\n    return pulita == pulita[::-1]\n\n\ndef parola_piu_lunga(frase):\n    migliore = ""\n    for p in frase.split():\n        if len(p) > len(migliore):\n            migliore = p\n    return migliore'))

# ------------------------------------------------------------ 6
sec('Liste', 'creare, indici, append, modificare, sum/min/max, ordinare, comprehension, liste di liste', [
 L('01-liste', 'Creare una lista',
   """Una **lista** contiene più valori in ordine, tra parentesi quadre:

```python
zaino = ["spada", "pozione", "mappa"]
zaino[0]      # 'spada'
zaino[-1]     # 'mappa'
len(zaino)    # 3
```""",
   'numeri = [4, 8, 15]\nprint(numeri[1], len(numeri))',
   'Crea la lista `pianeti` con `"Mercurio"`, `"Venere"` e `"Terra"`, poi la variabile `ultimo` con l\'ultimo elemento (usando l\'indice, non scrivendo il nome).',
   'pianeti = ["Mercurio", "Venere", "Terra"]\nultimo = pianeti[-1]',
   'eq("pianeti", pianeti, ["Mercurio", "Venere", "Terra"])\neq("ultimo", ultimo, "Terra")',
   ['Gli elementi tra `[ ]`, separati da virgole.', 'L\'ultimo elemento è `pianeti[-1]`.']),
 L('02-append', 'Aggiungere e togliere',
   """- `lista.append(x)` aggiunge in fondo
- `lista.insert(0, x)` aggiunge in una posizione
- `lista.remove(x)` toglie il primo `x`
- `lista.pop()` toglie (e restituisce) l'ultimo""",
   'z = ["spada"]\nz.append("scudo")\nz.remove("spada")\nprint(z)',
   'Definisci `aggiorna_zaino(zaino, nuovo, vecchio)`: aggiunge `nuovo` in fondo, toglie `vecchio` e restituisce la lista.',
   'def aggiorna_zaino(zaino, nuovo, vecchio):\n    zaino.append(nuovo)\n    zaino.remove(vecchio)\n    return zaino',
   'eq("zaino", aggiorna_zaino(["corda", "torcia"], "mappa", "corda"), ["torcia", "mappa"])',
   ['Prima `zaino.append(nuovo)`.', 'Poi `zaino.remove(vecchio)` e `return zaino`.']),
 L('03-modificare', 'Modificare un elemento',
   """Una lista si può **modificare** assegnando a una posizione:

```python
vite = [3, 3, 3]
vite[1] = 2      # [3, 2, 3]
```

Per sapere se un valore c'è: `"spada" in zaino`.""",
   'punti = [10, 20, 30]\npunti[0] += 5\nprint(punti)',
   'Definisci `colpisci(vite, i)`: toglie 1 alla vita in posizione `i` (senza scendere sotto 0) e restituisce la lista.',
   'def colpisci(vite, i):\n    if vite[i] > 0:\n        vite[i] -= 1\n    return vite',
   'eq("colpo", colpisci([3, 3, 3], 1), [3, 2, 3])\neq("già a zero", colpisci([0, 1], 0), [0, 1])',
   ['`vite[i] -= 1` toglie una vita.', 'Prima controlla `if vite[i] > 0:`.']),
 L('04-sum-min-max', 'Funzioni utili sulle liste',
   """Python ha funzioni pronte per le liste di numeri:

```python
voti = [7, 9, 6]
sum(voti)   # 22
min(voti)   # 6
max(voti)   # 9
```

La media è `sum(voti) / len(voti)`.""",
   'oro = [30, 10, 50]\nprint(max(oro) - min(oro))',
   'Definisci `media_senza_estremi(voti)`: la media dei voti dopo aver tolto un minimo e un massimo (la lista ha almeno 3 voti).',
   'def media_senza_estremi(voti):\n    return (sum(voti) - min(voti) - max(voti)) / (len(voti) - 2)',
   'eq("4 voti", media_senza_estremi([5, 8, 7, 10]), 7.5)\neq("3 voti", media_senza_estremi([1, 6, 9]), 6)',
   ['La somma senza estremi è `sum(voti) - min(voti) - max(voti)`.', 'Gli elementi rimasti sono `len(voti) - 2`.']),
 L('05-sorted', 'Ordinare',
   """- `sorted(lista)` restituisce una **nuova** lista ordinata
- `lista.sort()` ordina **la lista stessa**
- `reverse=True` per l'ordine decrescente

```python
sorted([3, 1, 2])                 # [1, 2, 3]
sorted(["b", "a"], reverse=True)  # ['b', 'a']
```""",
   'n = [5, 2, 9]\nprint(sorted(n), n)',
   'Definisci `podio(punteggi)`: restituisce i 3 punteggi più alti, dal più alto (la lista originale non va modificata).',
   'def podio(punteggi):\n    return sorted(punteggi, reverse=True)[:3]',
   'p = [40, 90, 10, 70, 85]\neq("podio", podio(p), [90, 85, 70])\neq("originale intatta", p, [40, 90, 10, 70, 85])',
   ['`sorted(..., reverse=True)` non cambia l\'originale.', 'Poi prendi i primi 3 con `[:3]`.']),
 L('06-comprehension', 'Liste in una riga: comprehension',
   """Una **list comprehension** costruisce una lista da un'altra in una riga:

```python
quadrati = [n * n for n in range(5)]           # [0, 1, 4, 9, 16]
pari = [n for n in numeri if n % 2 == 0]       # solo i pari
```

Forma: `[espressione for elemento in sequenza if condizione]`.""",
   'parole = ["re", "drago", "elfo"]\nprint([p.upper() for p in parole if len(p) > 2])',
   'Definisci `lunghezze_lunghe(parole)`: con una comprehension, restituisce le **lunghezze** delle parole con più di 3 lettere.',
   'def lunghezze_lunghe(parole):\n    return [len(p) for p in parole if len(p) > 3]',
   'eq("lunghezze", lunghezze_lunghe(["re", "drago", "elfo", "ok"]), [5, 4])',
   ['`[len(p) for p in parole if ...]`', 'La condizione è `len(p) > 3`.']),
 L('07-matrici', 'Liste di liste',
   """Una lista può contenere altre liste: è una **griglia** (matrice). Si usano due indici: `[riga][colonna]`.

```python
mappa = [[0, 1], [1, 0]]
mappa[0][1]    # 1
for riga in mappa:
    print(riga)
```""",
   'griglia = [[1, 2, 3], [4, 5, 6]]\nprint(griglia[1][2])',
   'Definisci `somma_righe(griglia)`: restituisce la lista delle somme di ogni riga.',
   'def somma_righe(griglia):\n    return [sum(riga) for riga in griglia]',
   'eq("somme", somma_righe([[1, 2], [3, 4], [5]]), [3, 7, 5])',
   ['Ogni riga è una lista: `sum(riga)`.', 'Una comprehension: `[sum(riga) for riga in griglia]`.']),
], dict(title='Boss: il quartiermastro delle liste',
  expl='Il quartiermastro gestisce l\'inventario della nave. Tre funzioni sulle liste.',
  phases=[
   dict(task='Scrivi `aggiungi_unico(lista, oggetto)`: aggiunge l\'oggetto solo se non c\'è già e restituisce la lista.',
        tests='eq("aggiunto", aggiungi_unico(["a"], "b"), ["a", "b"])\neq("doppione", aggiungi_unico(["a"], "a"), ["a"])', hints=['`if oggetto not in lista:`', 'Poi `lista.append(oggetto)` e `return lista`.']),
   dict(task='Scrivi `sopra_media(numeri)`: i numeri maggiori della media, nell\'ordine originale.',
        tests='eq("sopra", sopra_media([1, 5, 9, 3]), [5, 9])', hints=['Calcola prima la media.', 'Una comprehension con `if n > media`.']),
   dict(task='Scrivi `trasponi(griglia)`: scambia righe e colonne (`[[1, 2], [3, 4]]` → `[[1, 3], [2, 4]]`).',
        tests='eq("2x2", trasponi([[1, 2], [3, 4]]), [[1, 3], [2, 4]])\neq("2x3", trasponi([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])', hints=['La colonna `c` è `[riga[c] for riga in griglia]`.', '`[[riga[c] for riga in griglia] for c in range(len(griglia[0]))]`']),
  ],
  sol='def aggiungi_unico(lista, oggetto):\n    if oggetto not in lista:\n        lista.append(oggetto)\n    return lista\n\n\ndef sopra_media(numeri):\n    media = sum(numeri) / len(numeri)\n    return [n for n in numeri if n > media]\n\n\ndef trasponi(griglia):\n    return [[riga[c] for riga in griglia] for c in range(len(griglia[0]))]'))

# ------------------------------------------------------------ 7
sec('Dizionari, insiemi e tuple', 'dizionari, get, iterare, contare, set, tuple', [
 L('01-dizionari', 'Dizionari: chiave → valore',
   """Un **dizionario** associa delle **chiavi** a dei **valori**, tra graffe:

```python
eroe = {"nome": "Ada", "livello": 7}
eroe["nome"]          # 'Ada'
eroe["oro"] = 50      # aggiunge una chiave
eroe["livello"] += 1  # modifica
```""",
   'capitali = {"Italia": "Roma", "Francia": "Parigi"}\nprint(capitali["Francia"])',
   'Crea il dizionario `drago` con `"nome": "Fiamma"` e `"vita": 100`, poi aggiungi la chiave `"elemento"` con valore `"fuoco"` e togli 30 alla vita.',
   'drago = {"nome": "Fiamma", "vita": 100}\ndrago["elemento"] = "fuoco"\ndrago["vita"] -= 30',
   'eq("drago", drago, {"nome": "Fiamma", "vita": 70, "elemento": "fuoco"})',
   ['Crea il dizionario con le graffe.', 'Poi `drago["elemento"] = "fuoco"` e `drago["vita"] -= 30`.']),
 L('02-get', 'Chiavi che mancano: in e get',
   """Leggere una chiave che non esiste dà errore (`KeyError`). Due soluzioni:

```python
"oro" in eroe            # True/False: la chiave c'è?
eroe.get("oro", 0)       # il valore, o 0 se manca
```""",
   'prezzi = {"spada": 50}\nprint(prezzi.get("arco", "non disponibile"))',
   'Definisci `prezzo(listino, oggetto)`: restituisce il prezzo dal dizionario `listino`, oppure `-1` se l\'oggetto non c\'è.',
   'def prezzo(listino, oggetto):\n    return listino.get(oggetto, -1)',
   'eq("presente", prezzo({"spada": 50}, "spada"), 50)\neq("assente", prezzo({"spada": 50}, "arco"), -1)',
   ['`listino.get(oggetto, -1)`', 'Senza `get`: `if oggetto in listino:`.']),
 L('03-iterare', 'Scorrere un dizionario',
   """Si può scorrere un dizionario in tre modi:

```python
for chiave in voti: ...               # solo le chiavi
for valore in voti.values(): ...      # solo i valori
for nome, voto in voti.items(): ...   # coppie chiave, valore
```""",
   'voti = {"Ada": 9, "Bob": 6}\nfor nome, voto in voti.items():\n    print(nome, voto)',
   'Definisci `promossi(voti)`: la lista (in ordine alfabetico) dei nomi con voto **almeno 6**.',
   'def promossi(voti):\n    return sorted(nome for nome, v in voti.items() if v >= 6)',
   'eq("promossi", promossi({"Zoe": 7, "Bob": 5, "Ada": 6}), ["Ada", "Zoe"])',
   ['Scorri `voti.items()`.', 'Raccogli i nomi con voto ≥ 6 e ordina con `sorted`.']),
 L('04-contare', 'Contare con un dizionario',
   """Un uso classico: **contare** quante volte compare ogni elemento.

```python
conteggi = {}
for parola in parole:
    conteggi[parola] = conteggi.get(parola, 0) + 1
```""",
   'c = {}\nfor l in "mamma":\n    c[l] = c.get(l, 0) + 1\nprint(c)',
   'Definisci `conta_parole(frase)`: un dizionario con quante volte compare ogni parola (in minuscolo).',
   'def conta_parole(frase):\n    conteggi = {}\n    for p in frase.lower().split():\n        conteggi[p] = conteggi.get(p, 0) + 1\n    return conteggi',
   'eq("conteggi", conta_parole("Il gatto e il topo"), {"il": 2, "gatto": 1, "e": 1, "topo": 1})',
   ['Parti da `conteggi = {}`.', '`conteggi[p] = conteggi.get(p, 0) + 1`']),
 L('05-set', 'Insiemi: set',
   """Un **set** contiene valori **senza doppioni** e senza ordine:

```python
s = set([1, 1, 2])    # {1, 2}
a & b                 # elementi in comune
a | b                 # tutti
a - b                 # in a ma non in b
```""",
   'visti = {"Roma", "Milano"}\nvisti.add("Roma")\nprint(len(visti))',
   'Definisci `in_comune(a, b)`: la lista **ordinata** degli elementi presenti in entrambe le liste, senza doppioni.',
   'def in_comune(a, b):\n    return sorted(set(a) & set(b))',
   'eq("comuni", in_comune([3, 1, 2, 2], [2, 3, 4]), [2, 3])\neq("nessuno", in_comune([1], [2]), [])',
   ['Trasforma in set: `set(a) & set(b)`.', 'Poi `sorted(...)` restituisce una lista ordinata.']),
 L('06-tuple', 'Tuple: liste che non cambiano',
   """Una **tupla** è come una lista ma **non si può modificare**. Si scrive con le tonde:

```python
punto = (3, 4)
x, y = punto     # spacchettamento
```

Le tuple vanno bene per dati fissi (coordinate, coppie) e possono essere chiavi di dizionario.""",
   'colori = {(255, 0, 0): "rosso"}\nprint(colori[(255, 0, 0)])',
   'Definisci `distanza(p, q)`: la distanza "a scacchiera" tra due punti tupla, cioè `|x1 - x2| + |y1 - y2|` (`abs` dà il valore assoluto).',
   'def distanza(p, q):\n    x1, y1 = p\n    x2, y2 = q\n    return abs(x1 - x2) + abs(y1 - y2)',
   'eq("distanza", distanza((1, 2), (4, 6)), 7)\neq("stesso punto", distanza((0, 0), (0, 0)), 0)',
   ['Spacchetta: `x1, y1 = p`.', '`abs(x1 - x2) + abs(y1 - y2)`']),
], dict(title='Boss: il bibliotecario oscuro',
  expl='Il bibliotecario archivia tutto in dizionari e insiemi.',
  phases=[
   dict(task='Scrivi `inventario(oggetti)`: un dizionario oggetto → quantità a partire dalla lista `oggetti`.',
        tests='eq("inventario", inventario(["spada", "pozione", "pozione"]), {"spada": 1, "pozione": 2})', hints=['Conta con `get`.', '`inv[o] = inv.get(o, 0) + 1`']),
   dict(task='Scrivi `piu_frequente(oggetti)`: l\'oggetto più presente (a parità, il primo in ordine alfabetico).',
        tests='eq("frequente", piu_frequente(["b", "a", "b", "a", "c"]), "a")', hints=['Usa `inventario`.', 'Scorri le chiavi ordinate e tieni la migliore.']),
   dict(task='Scrivi `mancanti(richiesti, posseduti)`: la lista ordinata degli oggetti richiesti che non possiedi.',
        tests='eq("mancanti", mancanti(["mappa", "corda", "torcia"], ["corda"]), ["mappa", "torcia"])', hints=['Differenza tra set: `set(richiesti) - set(posseduti)`.', 'Poi `sorted(...)`.']),
  ],
  sol='def inventario(oggetti):\n    inv = {}\n    for o in oggetti:\n        inv[o] = inv.get(o, 0) + 1\n    return inv\n\n\ndef piu_frequente(oggetti):\n    inv = inventario(oggetti)\n    migliore = None\n    for o in sorted(inv):\n        if migliore is None or inv[o] > inv[migliore]:\n            migliore = o\n    return migliore\n\n\ndef mancanti(richiesti, posseduti):\n    return sorted(set(richiesti) - set(posseduti))'))

# ------------------------------------------------------------ 8
sec('Gestire gli errori', 'try/except, tipi di eccezione, raise, else e finally, eccezioni personalizzate', [
 L('01-try', 'Prevedere gli errori: try/except',
   """Se un'operazione può fallire, mettila in un `try`: se succede un errore, Python salta all'`except` invece di fermarsi.

```python
try:
    n = int("ciao")
except ValueError:
    n = 0
```""",
   'try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print("impossibile")',
   'Definisci `numero_o_zero(testo)`: converte il testo in intero con `int(...)`; se non è un numero valido restituisce 0.',
   'def numero_o_zero(testo):\n    try:\n        return int(testo)\n    except ValueError:\n        return 0',
   'eq("valido", numero_o_zero("42"), 42)\neq("non valido", numero_o_zero("abc"), 0)',
   ['`int("abc")` lancia `ValueError`.', '`try: return int(testo)` / `except ValueError: return 0`']),
 L('02-tipi', 'Errori diversi, risposte diverse',
   """Ogni errore ha un **tipo**. Si possono gestire in modo diverso con più `except`:

```python
try:
    risultato = lista[i] / divisore
except IndexError:
    ...
except ZeroDivisionError:
    ...
```

Tipi comuni: `ValueError`, `TypeError`, `KeyError`, `IndexError`, `ZeroDivisionError`.""",
   'try:\n    {}["x"]\nexcept KeyError:\n    print("chiave mancante")',
   'Definisci `dividi(lista, i, d)`: restituisce `lista[i] / d`; se l\'indice non esiste restituisce `"indice"`, se `d` è 0 restituisce `"zero"`.',
   'def dividi(lista, i, d):\n    try:\n        return lista[i] / d\n    except IndexError:\n        return "indice"\n    except ZeroDivisionError:\n        return "zero"',
   'eq("ok", dividi([10, 20], 1, 4), 5)\neq("indice", dividi([10], 5, 1), "indice")\neq("zero", dividi([10], 0, 0), "zero")',
   ['Due `except`: `IndexError` e `ZeroDivisionError`.', 'Nel `try` c\'è solo `return lista[i] / d`.']),
 L('03-raise', 'Segnalare un errore: raise',
   """Anche tu puoi **lanciare** un errore quando i dati non vanno bene:

```python
def imposta_eta(eta):
    if eta < 0:
        raise ValueError("età negativa")
    return eta
```""",
   'def radice(x):\n    if x < 0:\n        raise ValueError("negativo")\n    return x ** 0.5',
   'Definisci `preleva(saldo, importo)`: restituisce il nuovo saldo; se l\'importo supera il saldo lancia `ValueError`.',
   'def preleva(saldo, importo):\n    if importo > saldo:\n        raise ValueError("saldo insufficiente")\n    return saldo - importo',
   'eq("prelievo", preleva(100, 30), 70)\ntry:\n    preleva(10, 50)\n    check("lancia ValueError", False, "con un importo troppo alto deve lanciare ValueError")\nexcept ValueError:\n    check("lancia ValueError", True)',
   ['`if importo > saldo: raise ValueError("...")`', 'Altrimenti `return saldo - importo`.']),
 L('04-finally', 'else e finally',
   """- `else` (dopo gli `except`) si esegue se **non** ci sono stati errori
- `finally` si esegue **sempre**, errore o no (per "pulire")

```python
try:
    n = int(testo)
except ValueError:
    print("non valido")
else:
    print("ok", n)
finally:
    print("fine")
```""",
   'try:\n    x = 1\nexcept ValueError:\n    print("errore")\nelse:\n    print("tutto bene")\nfinally:\n    print("fine")',
   'Definisci `prova(testo, registro)`: prova a convertire `testo` in intero; aggiungi a `registro` (una lista) `"ok"` se riesce o `"errore"` se fallisce, e **in ogni caso** `"fine"`. Restituisci il numero o `None`.',
   'def prova(testo, registro):\n    risultato = None\n    try:\n        risultato = int(testo)\n    except ValueError:\n        registro.append("errore")\n    else:\n        registro.append("ok")\n    finally:\n        registro.append("fine")\n    return risultato',
   'r = []\neq("valido", prova("5", r), 5)\neq("registro ok", r, ["ok", "fine"])\nr2 = []\neq("non valido", prova("x", r2), None)\neq("registro errore", r2, ["errore", "fine"])',
   ['`except ValueError` → "errore"; `else` → "ok"; `finally` → "fine".', 'Restituisci il risultato dopo il blocco `try`.']),
 L('05-personalizzate', 'Eccezioni personalizzate',
   """Puoi creare i **tuoi** tipi di errore come classi che ereditano da `Exception`:

```python
class PozioneFinita(Exception):
    pass

raise PozioneFinita("borsa vuota")
```

Così chi usa il tuo codice può gestire proprio quell'errore con `except PozioneFinita:`.""",
   'class TroppoCaldo(Exception):\n    pass\n\ntry:\n    raise TroppoCaldo("40 gradi")\nexcept TroppoCaldo as e:\n    print("errore:", e)',
   'Crea l\'eccezione `ManaInsufficiente` e la funzione `lancia(mana, costo)`: restituisce il mana rimasto, oppure lancia `ManaInsufficiente` se il costo supera il mana.',
   'class ManaInsufficiente(Exception):\n    pass\n\n\ndef lancia(mana, costo):\n    if costo > mana:\n        raise ManaInsufficiente("mana insufficiente")\n    return mana - costo',
   'eq("lancio", lancia(20, 5), 15)\ntry:\n    lancia(3, 10)\n    check("lancia l\'eccezione", False, "deve lanciare ManaInsufficiente")\nexcept ManaInsufficiente:\n    check("lancia l\'eccezione", True)\ncheck("è un\'eccezione", issubclass(ManaInsufficiente, Exception))',
   ['`class ManaInsufficiente(Exception): pass`', 'Nella funzione: `raise ManaInsufficiente(...)`.']),
], dict(title='Boss: il validatore di incantesimi',
  expl='Il boss rifiuta ogni dato sbagliato. Costruisci un piccolo validatore.',
  phases=[
   dict(task='Crea l\'eccezione `IncantesimoNonValido` e la funzione `leggi_potenza(testo)`: converte in intero; se non è un numero lancia `IncantesimoNonValido`.',
        tests='eq("numero", leggi_potenza("7"), 7)\ntry:\n    leggi_potenza("forte")\n    check("non numero", False, "deve lanciare IncantesimoNonValido")\nexcept IncantesimoNonValido:\n    check("non numero", True)', hints=['Dentro `try` fai `int(testo)`.', 'Nell\'`except ValueError` lancia `IncantesimoNonValido`.']),
   dict(task='Scrivi `controlla(potenza)`: lancia `IncantesimoNonValido` se la potenza non è tra 1 e 10, altrimenti la restituisce.',
        tests='eq("valida", controlla(5), 5)\ntry:\n    controlla(11)\n    check("fuori intervallo", False, "11 non è valido")\nexcept IncantesimoNonValido:\n    check("fuori intervallo", True)', hints=['`if not 1 <= potenza <= 10:`', 'Poi `raise IncantesimoNonValido(...)`.']),
   dict(task='Scrivi `valida_tutti(testi)`: restituisce la lista delle potenze valide, **saltando** quelle che causano `IncantesimoNonValido`.',
        tests='eq("validi", valida_tutti(["3", "x", "12", "10"]), [3, 10])', hints=['Per ogni testo: `try: controlla(leggi_potenza(t))`.', '`except IncantesimoNonValido: continue`']),
  ],
  sol='class IncantesimoNonValido(Exception):\n    pass\n\n\ndef leggi_potenza(testo):\n    try:\n        return int(testo)\n    except ValueError:\n        raise IncantesimoNonValido("non è un numero")\n\n\ndef controlla(potenza):\n    if not 1 <= potenza <= 10:\n        raise IncantesimoNonValido("fuori intervallo")\n    return potenza\n\n\ndef valida_tutti(testi):\n    validi = []\n    for t in testi:\n        try:\n            validi.append(controlla(leggi_potenza(t)))\n        except IncantesimoNonValido:\n            continue\n    return validi'))

# ------------------------------------------------------------ 9
sec('Oggetti e classi', 'classi, __init__, metodi, __str__, ereditarietà, super', [
 L('01-classe', 'Una classe e i suoi oggetti',
   """Una **classe** è uno stampo per creare **oggetti** con i loro dati. `__init__` prepara ogni nuovo oggetto; `self` è l'oggetto stesso:

```python
class Eroe:
    def __init__(self, nome):
        self.nome = nome
        self.vita = 100

ada = Eroe("Ada")
print(ada.nome, ada.vita)
```""",
   'class Punto:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\np = Punto(3, 4)\nprint(p.x)',
   'Crea la classe `Pozione` con `__init__(self, nome, potenza)` che salva i due valori, e l\'attributo `usata` che parte da `False`.',
   'class Pozione:\n    def __init__(self, nome, potenza):\n        self.nome = nome\n        self.potenza = potenza\n        self.usata = False',
   'p = Pozione("cura", 20)\neq("nome", p.nome, "cura")\neq("potenza", p.potenza, 20)\neq("non usata", p.usata, False)',
   ['`def __init__(self, nome, potenza):`', 'Salva con `self.nome = nome` ecc., e `self.usata = False`.']),
 L('02-metodi', 'Metodi',
   """I **metodi** sono funzioni dentro la classe: lavorano sui dati dell'oggetto tramite `self`.

```python
class Conto:
    def __init__(self):
        self.saldo = 0
    def deposita(self, x):
        self.saldo += x
```""",
   'class Contatore:\n    def __init__(self):\n        self.n = 0\n    def clic(self):\n        self.n += 1\n\nc = Contatore()\nc.clic()\nprint(c.n)',
   'Crea la classe `Eroe` con `__init__(self, nome)` (vita 100) e il metodo `colpito(danno)` che toglie vita (minimo 0) e restituisce la vita rimasta.',
   'class Eroe:\n    def __init__(self, nome):\n        self.nome = nome\n        self.vita = 100\n\n    def colpito(self, danno):\n        self.vita = max(0, self.vita - danno)\n        return self.vita',
   'e = Eroe("Ada")\neq("colpo", e.colpito(30), 70)\neq("minimo 0", e.colpito(500), 0)',
   ['Nel metodo usa `self.vita`.', '`self.vita = max(0, self.vita - danno)`']),
 L('03-str', 'Descrivere un oggetto: __str__',
   """`__str__` dice come **stampare** un oggetto con `print` o `str()`:

```python
class Carta:
    def __init__(self, valore, seme):
        self.valore, self.seme = valore, seme
    def __str__(self):
        return f"{self.valore} di {self.seme}"
```""",
   'class Moneta:\n    def __init__(self, v):\n        self.v = v\n    def __str__(self):\n        return f"{self.v} oro"\n\nprint(Moneta(5))',
   'Crea la classe `Mostro` con `nome` e `livello`, e `__str__` che restituisce ad esempio `Slime (lv 3)`.',
   'class Mostro:\n    def __init__(self, nome, livello):\n        self.nome = nome\n        self.livello = livello\n\n    def __str__(self):\n        return f"{self.nome} (lv {self.livello})"',
   'eq("stampa", str(Mostro("Slime", 3)), "Slime (lv 3)")',
   ['`def __str__(self): return ...`', 'Usa una f-string con `self.nome` e `self.livello`.']),
 L('04-ereditarieta', 'Ereditarietà',
   """Una classe può **ereditare** da un'altra: riceve tutti i suoi metodi e può aggiungerne o **ridefinirne** alcuni.

```python
class Animale:
    def verso(self):
        return "..."

class Gatto(Animale):
    def verso(self):
        return "miao"
```""",
   'class Veicolo:\n    def ruote(self):\n        return 4\n\nclass Bici(Veicolo):\n    def ruote(self):\n        return 2\n\nprint(Bici().ruote())',
   'Data la classe `Arma` (già scritta), crea `Spada` che eredita da `Arma` e ridefinisce `danno()` per restituire 10, e `Arco` che restituisce 6.',
   'class Arma:\n    def danno(self):\n        return 1\n\n    def descrivi(self):\n        return f"danno {self.danno()}"\n\n\nclass Spada(Arma):\n    def danno(self):\n        return 10\n\n\nclass Arco(Arma):\n    def danno(self):\n        return 6',
   'eq("spada", Spada().danno(), 10)\neq("arco", Arco().descrivi(), "danno 6")\ncheck("Spada è un\'Arma", isinstance(Spada(), Arma))',
   ['`class Spada(Arma):` e dentro `def danno(self): return 10`.', '`descrivi` è ereditato: non va riscritto.'],
   start='class Arma:\n    def danno(self):\n        return 1\n\n    def descrivi(self):\n        return f"danno {self.danno()}"\n\n\n# scrivi qui Spada e Arco\n'),
 L('05-super', 'Riutilizzare il padre: super()',
   """Con `super()` una sottoclasse chiama il metodo della classe **madre**, per esempio per riusare il suo `__init__` e aggiungere qualcosa:

```python
class Mago(Eroe):
    def __init__(self, nome):
        super().__init__(nome)   # nome e vita come un Eroe
        self.mana = 50
```""",
   'class A:\n    def saluta(self):\n        return "ciao"\n\nclass B(A):\n    def saluta(self):\n        return super().saluta() + "!"\n\nprint(B().saluta())',
   'Data la classe `Eroe` (già scritta), crea `Mago(Eroe)` che con `super()` riusa l\'`__init__` e aggiunge `mana = 50`, e il metodo `incanta(costo)` che toglie mana e restituisce il mana rimasto.',
   'class Eroe:\n    def __init__(self, nome):\n        self.nome = nome\n        self.vita = 100\n\n\nclass Mago(Eroe):\n    def __init__(self, nome):\n        super().__init__(nome)\n        self.mana = 50\n\n    def incanta(self, costo):\n        self.mana -= costo\n        return self.mana',
   'm = Mago("Merlo")\neq("nome ereditato", m.nome, "Merlo")\neq("vita ereditata", m.vita, 100)\neq("incantesimo", m.incanta(20), 30)',
   ['`super().__init__(nome)` nel costruttore del Mago.', 'Poi `self.mana = 50`.'],
   start='class Eroe:\n    def __init__(self, nome):\n        self.nome = nome\n        self.vita = 100\n\n\n# scrivi qui la classe Mago\n'),
], dict(title='Boss: l\'arena degli oggetti',
  expl='Nell\'arena combattono oggetti. Costruisci le classi una fase alla volta.',
  phases=[
   dict(task='Crea `Combattente` con `nome`, `vita` e `forza` (dal costruttore), il metodo `vivo()` e il metodo `colpisci(altro)` che toglie `forza` alla vita dell\'altro (minimo 0).',
        tests='a = Combattente("A", 30, 10)\nb = Combattente("B", 15, 4)\na.colpisci(b)\neq("colpo", b.vita, 5)\na.colpisci(b)\neq("minimo 0", b.vita, 0)\neq("sconfitto", b.vivo(), False)', hints=['`altro.vita = max(0, altro.vita - self.forza)`', '`vivo` restituisce `self.vita > 0`.']),
   dict(task='Crea `Golem(Combattente)` che subisce **metà** dei danni: aggiungi a `Combattente` un metodo `subisci(danno)` usato da `colpisci`, e ridefiniscilo nel Golem.',
        tests='g = Golem("G", 40, 3)\nCombattente("X", 10, 10).colpisci(g)\neq("metà danno", g.vita, 35)', hints=['`colpisci` chiama `altro.subisci(self.forza)`.', 'Nel Golem: `super().subisci(danno // 2)`.']),
   dict(task='Aggiungi `__str__` a `Combattente` (`"A: 30 PV"`) e la funzione `duello(a, b)` che li fa colpire a turno (prima `a`) finché uno cade e restituisce il nome del vincitore.',
        tests='eq("stampa", str(Combattente("A", 30, 1)), "A: 30 PV")\neq("duello", duello(Combattente("Ada", 20, 8), Combattente("Bob", 30, 5)), "Ada")', hints=['Un `while a.vivo() and b.vivo():` con due colpi per giro (controlla dopo il primo).', 'Restituisci `a.nome if a.vivo() else b.nome`.']),
  ],
  sol='class Combattente:\n    def __init__(self, nome, vita, forza):\n        self.nome = nome\n        self.vita = vita\n        self.forza = forza\n\n    def vivo(self):\n        return self.vita > 0\n\n    def subisci(self, danno):\n        self.vita = max(0, self.vita - danno)\n\n    def colpisci(self, altro):\n        altro.subisci(self.forza)\n\n    def __str__(self):\n        return f"{self.nome}: {self.vita} PV"\n\n\nclass Golem(Combattente):\n    def subisci(self, danno):\n        super().subisci(danno // 2)\n\n\ndef duello(a, b):\n    while a.vivo() and b.vivo():\n        a.colpisci(b)\n        if b.vivo():\n            b.colpisci(a)\n    return a.nome if a.vivo() else b.nome'))

# ------------------------------------------------------------ 10
sec('Python da esperti', 'lambda e key, enumerate e zip, comprehension di dizionari, generatori, decoratori, dataclass', [
 L('01-lambda', 'Funzioni lampo e key=',
   """Una **lambda** è una funzione senza nome in una riga: `lambda x: x * 2`. Serve soprattutto come `key` per ordinare:

```python
eroi = [("Ada", 9), ("Bob", 7)]
sorted(eroi, key=lambda e: e[1])    # ordina per il secondo elemento
max(parole, key=len)                # la parola più lunga
```""",
   'parole = ["kiwi", "banana", "fico"]\nprint(sorted(parole, key=len))',
   'Definisci `classifica(giocatori)`: riceve coppie `(nome, punti)` e le restituisce ordinate per punti **decrescenti** e, a parità, per nome.',
   'def classifica(giocatori):\n    return sorted(giocatori, key=lambda g: (-g[1], g[0]))',
   'eq("classifica", classifica([("Bob", 5), ("Ada", 9), ("Cid", 9)]), [("Ada", 9), ("Cid", 9), ("Bob", 5)])',
   ['La `key` può restituire una tupla: si confronta prima il primo elemento.', '`key=lambda g: (-g[1], g[0])`']),
 L('02-enumerate-zip', 'enumerate e zip',
   """- `enumerate(lista)` dà coppie **(indice, elemento)**
- `zip(a, b)` scorre **due liste insieme**

```python
for i, nome in enumerate(["Ada", "Bob"], start=1):
    print(i, nome)           # 1 Ada, 2 Bob
for nome, voto in zip(nomi, voti):
    ...
```""",
   'for i, c in enumerate("ok"):\n    print(i, c)',
   'Definisci `pagella(nomi, voti)`: restituisce righe come `"1. Ada: 9"` usando `enumerate` (da 1) e `zip`.',
   'def pagella(nomi, voti):\n    return [f"{i}. {n}: {v}" for i, (n, v) in enumerate(zip(nomi, voti), start=1)]',
   'eq("pagella", pagella(["Ada", "Bob"], [9, 7]), ["1. Ada: 9", "2. Bob: 7"])',
   ['`zip(nomi, voti)` dà le coppie; `enumerate(..., start=1)` le numera.', '`for i, (n, v) in enumerate(zip(nomi, voti), start=1)`']),
 L('03-dict-comp', 'Dizionari in una riga',
   """Anche i dizionari hanno la comprehension:

```python
quadrati = {n: n * n for n in range(4)}      # {0: 0, 1: 1, 2: 4, 3: 9}
lunghezze = {p: len(p) for p in parole}
```""",
   'prezzi = {"a": 10, "b": 20}\nprint({k: v * 2 for k, v in prezzi.items()})',
   'Definisci `scontati(prezzi, percentuale)`: un nuovo dizionario con ogni prezzo scontato della percentuale, usando una comprehension.',
   'def scontati(prezzi, percentuale):\n    return {k: v * (100 - percentuale) / 100 for k, v in prezzi.items()}',
   'eq("sconto 50", scontati({"spada": 40, "arco": 20}, 50), {"spada": 20, "arco": 10})',
   ['`{k: … for k, v in prezzi.items()}`', 'Il prezzo scontato è `v * (100 - percentuale) / 100`.']),
 L('04-generatori', 'Generatori: yield',
   """Una funzione con `yield` è un **generatore**: produce i valori **uno alla volta**, solo quando servono (utile per sequenze lunghe o infinite).

```python
def conta(n):
    i = 0
    while i < n:
        yield i
        i += 1

list(conta(3))   # [0, 1, 2]
```""",
   'def pari():\n    n = 0\n    while True:\n        yield n\n        n += 2\n\ng = pari()\nprint(next(g), next(g))',
   'Scrivi il generatore `fibonacci(n)` che produce i primi `n` numeri di Fibonacci (0, 1, 1, 2, 3, 5, …).',
   'def fibonacci(n):\n    a, b = 0, 1\n    for _ in range(n):\n        yield a\n        a, b = b, a + b',
   'eq("primi 7", list(fibonacci(7)), [0, 1, 1, 2, 3, 5, 8])\nimport types\ncheck("è un generatore", isinstance(fibonacci(3), types.GeneratorType), "usa yield")',
   ['Parti da `a, b = 0, 1`.', 'A ogni giro `yield a` e poi `a, b = b, a + b`.']),
 L('05-decoratori', 'Decoratori',
   """Un **decoratore** è una funzione che "avvolge" un'altra funzione per aggiungerle qualcosa, e si applica con `@`:

```python
def urlando(f):
    def nuova(*args):
        return f(*args).upper()
    return nuova

@urlando
def saluta(nome):
    return f"ciao {nome}"

saluta("ada")   # 'CIAO ADA'
```""",
   'def doppio(f):\n    def g(x):\n        return f(x) * 2\n    return g\n\n@doppio\ndef piu_uno(x):\n    return x + 1\n\nprint(piu_uno(3))',
   'Scrivi il decoratore `conta_chiamate` che aggiunge alla funzione decorata un attributo `chiamate` con il numero di volte che è stata chiamata.',
   'def conta_chiamate(f):\n    def nuova(*args, **kwargs):\n        nuova.chiamate += 1\n        return f(*args, **kwargs)\n    nuova.chiamate = 0\n    return nuova',
   '@conta_chiamate\ndef somma(a, b):\n    return a + b\n\neq("funziona", somma(2, 3), 5)\nsomma(1, 1)\neq("chiamate", somma.chiamate, 2)',
   ['Dentro il decoratore definisci `nuova(*args, **kwargs)` e restituiscila.', 'Usa un attributo della funzione: `nuova.chiamate = 0`, poi `+= 1` a ogni chiamata.']),
 L('06-dataclass', 'Classi di dati: dataclass',
   """`@dataclass` scrive per te `__init__`, `__repr__` e il confronto `==`, partendo dagli attributi con il loro tipo:

```python
from dataclasses import dataclass

@dataclass
class Punto:
    x: int
    y: int = 0

Punto(1) == Punto(1, 0)   # True
```""",
   'from dataclasses import dataclass\n\n@dataclass\nclass Gemma:\n    colore: str\n    valore: int\n\nprint(Gemma("rubino", 50))',
   'Crea la dataclass `Oggetto` con `nome` (str), `prezzo` (int) e `quantita` (int, predefinito 1), e il metodo `totale()` che restituisce prezzo × quantità.',
   'from dataclasses import dataclass\n\n\n@dataclass\nclass Oggetto:\n    nome: str\n    prezzo: int\n    quantita: int = 1\n\n    def totale(self):\n        return self.prezzo * self.quantita',
   'eq("totale", Oggetto("pozione", 5, 3).totale(), 15)\neq("predefinito", Oggetto("mappa", 12).quantita, 1)\neq("confronto", Oggetto("a", 1), Oggetto("a", 1, 1))',
   ['`from dataclasses import dataclass` e `@dataclass` sopra la classe.', 'Attributi con il tipo: `quantita: int = 1`.']),
], dict(title='Boss: il Re Spettro dei pitoni',
  expl='L\'ultimo boss di Python usa ogni strumento. Tre fasi, una sotto l\'altra.',
  phases=[
   dict(task='Crea la dataclass `Voce` con `nome` (str) e `punti` (int), e la funzione `top(voci, n)` che restituisce i nomi degli `n` migliori (punti decrescenti, a parità per nome).',
        tests='v = [Voce("Bob", 5), Voce("Ada", 9), Voce("Cid", 9)]\neq("top 2", top(v, 2), ["Ada", "Cid"])', hints=['`sorted(voci, key=lambda v: (-v.punti, v.nome))`', 'Poi i nomi dei primi n.']),
   dict(task='Scrivi il generatore `a_blocchi(lista, k)` che produce la lista a pezzi di `k` elementi (l\'ultimo può essere più corto).',
        tests='eq("blocchi", list(a_blocchi([1, 2, 3, 4, 5], 2)), [[1, 2], [3, 4], [5]])', hints=['`for i in range(0, len(lista), k):`', '`yield lista[i:i + k]`']),
   dict(task='Scrivi il decoratore `memorizza` che ricorda i risultati già calcolati (in un dizionario per argomento) e usalo su `lenta(n)` = n * n con un contatore globale `calcoli` che conta le esecuzioni vere.',
        tests='calcoli = 0\neq("risultato", lenta(4), 16)\nlenta(4)\nlenta(4)\neq("una sola esecuzione", calcoli, 1)', hints=['Nel decoratore: `memo = {}`; se `n in memo` restituisci `memo[n]`.', 'In `lenta`: `global calcoli` e `calcoli += 1`.']),
  ],
  sol='from dataclasses import dataclass\n\n\n@dataclass\nclass Voce:\n    nome: str\n    punti: int\n\n\ndef top(voci, n):\n    return [v.nome for v in sorted(voci, key=lambda v: (-v.punti, v.nome))[:n]]\n\n\ndef a_blocchi(lista, k):\n    for i in range(0, len(lista), k):\n        yield lista[i:i + k]\n\n\ndef memorizza(f):\n    memo = {}\n\n    def nuova(n):\n        if n not in memo:\n            memo[n] = f(n)\n        return memo[n]\n    return nuova\n\n\ncalcoli = 0\n\n\n@memorizza\ndef lenta(n):\n    global calcoli\n    calcoli += 1\n    return n * n'))
