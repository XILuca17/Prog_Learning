# Corso di Go: un concetto per livello. Vedi scripts/course/build.py
# Il codice è scritto con 4 spazi e convertito in tabulazioni alla fine (gofmt usa i tab).
import re

FENCE = 'go'
S = []


def imports(imps):
    if not imps:
        return ''
    if len(imps) == 1:
        return f'import "{imps[0]}"\n\n'
    return 'import (\n' + ''.join(f'    "{i}"\n' for i in imps) + ')\n\n'


def prog(body='', main='', imps=('fmt',)):
    """Un programma completo: package, import, corpo e main."""
    m = '\n'.join('    ' + l if l else '' for l in main.split('\n')) if main else ''
    b = body.strip('\n') + '\n\n' if body else ''
    return f'package main\n\n{imports(imps)}{b}func main() {{\n{m}\n}}\n'


MAIN = prog(main='// scrivi qui')
COMMENT = MAIN.rstrip('\n')


def stub(sigs, main, imps=('fmt',)):
    """Codice iniziale: funzioni vuote (firma, valore zero) da completare."""
    body = '\n\n'.join(f'func {s} {{\n    // scrivi qui\n' + (f'    return {z}\n' if z else '') + '}' for s, z in sigs)
    return prog(body, main, imps)


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def P(id, title, expl, ex, code, hints):
    return dict(id=id, title=title, type='predict', expl=expl, ex=ex, code=code, hints=hints)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol, start=None):
    d = dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol)
    if start:
        d['start'] = start
    return d


# ------------------------------------------------------------ 1
sec('Primi passi', 'Println, variabili, tipi e conversioni, costanti, Printf', [
 L('01-println', 'Il primo programma',
   """Ogni programma Go inizia con `package main` e parte dalla funzione `main`. Per stampare si usa il pacchetto `fmt`, importato con `import`:

```go
package main

import "fmt"

func main() {
    fmt.Println("Ciao!")
}
```

`fmt.Println` stampa i valori separati da spazi e va a capo.""",
   'fmt.Println("Benvenuto in PixelCode")\nfmt.Println("Punti:", 42)',
   'Dentro `main`, stampa esattamente la riga `Ciao, mondo!`',
   prog(main='fmt.Println("Ciao, mondo!")'),
   'check("stampa Ciao, mondo!", OUTPUT == "Ciao, mondo!\\n", "atteso: Ciao, mondo!")',
   ['`fmt.Println("Ciao, mondo!")` dentro le graffe di `main`.', 'Attenzione a maiuscole e punteggiatura.']),
 L('02-variabili', 'Variabili: var e :=',
   """Una variabile si dichiara con `var` (indicando il tipo) oppure, più spesso, con `:=` che **deduce** il tipo:

```go
var vite int = 3
oro := 50       // int
nome := "Ada"   // string
oro += 10
```

`:=` si usa solo la prima volta; poi si assegna con `=`.""",
   'monete := 10\nmonete = monete * 3\nfmt.Println(monete)',
   'Crea `monete := 20`, poi **aggiungi 15** e **raddoppia**, e stampa il risultato.',
   prog(main='monete := 20\nmonete += 15\nmonete *= 2\nfmt.Println(monete)'),
   'check("stampa 70", OUTPUT == "70\\n", "atteso: 70")',
   ['`monete += 15` e poi `monete *= 2`.', 'Alla fine `fmt.Println(monete)`.']),
 L('03-tipi', 'Tipi e conversioni',
   """Go è **tipizzato**: `int` (interi), `float64` (con la virgola), `string`, `bool`. Tra due `int`, `/` è una divisione **intera**; per avere i decimali bisogna **convertire**:

```go
a, b := 7, 2
fmt.Println(a / b)                     // 3
fmt.Println(a % b)                     // 1 (resto)
fmt.Println(float64(a) / float64(b))   // 3.5
```

Go non mescola mai tipi diversi da solo: `int + float64` è un errore.""",
   'minuti := 135\nfmt.Println(minuti/60, "ore e", minuti%60, "minuti")',
   'Completa `Media(a, b int) float64`: la media **con la virgola** di due interi.',
   prog('func Media(a, b int) float64 {\n    return float64(a+b) / 2\n}', 'fmt.Println(Media(3, 4))'),
   'eq("3 e 4", Media(3, 4), 3.5)\neq("2 e 4", Media(2, 4), 3.0)',
   ['Converti la somma: `float64(a+b)`.', 'Poi dividi per 2.'], start=stub([('Media(a, b int) float64', '0')], 'fmt.Println(Media(3, 4))')),
 L('04-costanti', 'Costanti',
   """Le **costanti** si dichiarano con `const` e non possono cambiare. Spesso stanno fuori dalle funzioni:

```go
const VitaMassima = 100
const Pi = 3.14159
```""",
   'const Giorni = 7\nfmt.Println(Giorni * 4, "giorni in 4 settimane")',
   'Dichiara la costante `SecondiInUnOra` (3600) e completa `Secondi(ore, minuti int) int` usandola.',
   prog('const SecondiInUnOra = 3600\n\nfunc Secondi(ore, minuti int) int {\n    return ore*SecondiInUnOra + minuti*60\n}', 'fmt.Println(Secondi(1, 30))'),
   'eq("costante", SecondiInUnOra, 3600)\neq("1h30", Secondi(1, 30), 5400)\neq("0h1", Secondi(0, 1), 60)',
   ['`const SecondiInUnOra = 3600` fuori da tutte le funzioni.', 'Un minuto sono 60 secondi.'], start=stub([('Secondi(ore, minuti int) int', '0')], 'fmt.Println(Secondi(1, 30))')),
 L('05-printf', 'Testo formattato: Printf e Sprintf',
   """`fmt.Printf` stampa usando dei **segnaposto**; `fmt.Sprintf` fa lo stesso ma **restituisce** la stringa:

| | |
|---|---|
| `%d` | intero |
| `%s` | stringa |
| `%.2f` | decimale con 2 cifre |
| `%v` | qualsiasi valore |

```go
s := fmt.Sprintf("%s ha %d anni", "Ada", 36)
fmt.Printf("Prezzo: %.2f\\n", 3.5)   // Printf non va a capo da solo
```""",
   'fmt.Printf("%s è al livello %d\\n", "Luna", 4)',
   'Completa `Scheda(nome string, livello int, oro float64) string` che restituisce ad esempio `Luna lv4 - 12.50 oro`.',
   prog('func Scheda(nome string, livello int, oro float64) string {\n    return fmt.Sprintf("%s lv%d - %.2f oro", nome, livello, oro)\n}', 'fmt.Println(Scheda("Luna", 4, 12.5))'),
   'eq("Luna", Scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro")\neq("Bob", Scheda("Bob", 10, 3), "Bob lv10 - 3.00 oro")',
   ['`fmt.Sprintf("%s lv%d - %.2f oro", ...)`', '`%.2f` mostra sempre due decimali.'], start=stub([('Scheda(nome string, livello int, oro float64) string', '""')], 'fmt.Println(Scheda("Luna", 4, 12.5))')),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera, `Println` separa i valori con spazi, `Print` non va a capo e non mette spazi tra stringhe.',
   'fmt.Print("a")\nfmt.Print("b")\nfmt.Println()',
   prog(main='x, y := 7, 2\nfmt.Println(x / y)\nfmt.Println(float64(x) / 2)\nfmt.Println("x", x, "y", y)\nfmt.Print("A", "B")\nfmt.Println()\nfmt.Printf("%d-%d\\n", y, x)'),
   ['`float64(7) / 2` è 3.5.', '`Print` tra due stringhe non mette spazi.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Scrivi `Totale(prezzo, quantita int) int`.', 'eq("totale", Totale(12, 5), 60)', ['`return prezzo * quantita`', 'Tipo di ritorno `int`.']),
   ('Scrivi `Resto(pagato, totale int) (int, int)`: restituisce quante monete da 20 e l\'avanzo del resto. (Una funzione Go può restituire **due valori**.)', 'm, a := Resto(100, 60)\neq("monete da 20", m, 2)\neq("avanzo", a, 0)\nm, a = Resto(50, 3)\neq("monete 47", m, 2)\neq("avanzo 47", a, 7)', ['`r := pagato - totale`', '`return r / 20, r % 20`']),
   ('Scrivi `Scontrino(quantita, prezzo int) string` → `5 pozioni x 12 = 60`.', 'eq("scontrino", Scontrino(5, 12), "5 pozioni x 12 = 60")', ['Usa `fmt.Sprintf` con tre `%d`.', 'Puoi riusare `Totale`.']),
 ], prog('func Totale(prezzo, quantita int) int {\n    return prezzo * quantita\n}\n\nfunc Resto(pagato, totale int) (int, int) {\n    r := pagato - totale\n    return r / 20, r % 20\n}\n\nfunc Scontrino(quantita, prezzo int) string {\n    return fmt.Sprintf("%d pozioni x %d = %d", quantita, prezzo, Totale(prezzo, quantita))\n}', 'fmt.Println(Scontrino(5, 12))'),
   start=prog('// scrivi qui le funzioni', 'fmt.Println("negozio aperto")')))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'bool, if, else, else if, && || !, if con inizializzazione, switch', [
 L('01-bool', 'Vero o falso',
   """I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `bool`: `true` o `false`.

```go
vite := 0
sconfitto := vite == 0   // true
```""",
   'fmt.Println(5 > 3, "a" == "b")',
   'Completa `Sconfitto(vite int) bool`: vero se le vite sono 0 o meno.',
   prog('func Sconfitto(vite int) bool {\n    return vite <= 0\n}', 'fmt.Println(Sconfitto(0))'),
   'eq("0 vite", Sconfitto(0), true)\neq("3 vite", Sconfitto(3), false)\neq("-1", Sconfitto(-1), true)',
   ['`return vite <= 0`', 'Il confronto stesso è il valore.'], start=stub([('Sconfitto(vite int) bool', 'false')], 'fmt.Println(Sconfitto(0))')),
 L('02-if', 'Se... altrimenti: if ed else',
   """In Go la condizione dell'`if` **non** va tra parentesi, ma le graffe sono obbligatorie:

```go
if punti >= 100 {
    fmt.Println("Superato!")
} else {
    fmt.Println("Riprova")
}
```""",
   'eta := 15\nif eta >= 18 {\n    fmt.Println("maggiorenne")\n} else {\n    fmt.Println("minorenne")\n}',
   'Completa `Segno(n int) string`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.',
   prog('func Segno(n int) string {\n    if n > 0 {\n        return "positivo"\n    } else {\n        return "non positivo"\n    }\n}', 'fmt.Println(Segno(5))'),
   'eq("5", Segno(5), "positivo")\neq("-2", Segno(-2), "non positivo")\neq("0", Segno(0), "non positivo")',
   ['`if n > 0 { ... } else { ... }`', 'Nessuna parentesi tonda attorno alla condizione.'], start=stub([('Segno(n int) string', '""')], 'fmt.Println(Segno(5))')),
 L('03-else-if', 'Più casi: else if',
   """`else if` aggiunge altri casi, controllati in ordine:

```go
if voto >= 9 {
    return "ottimo"
} else if voto >= 6 {
    return "sufficiente"
}
return "insufficiente"
```""",
   't := 18\nif t > 25 {\n    fmt.Println("caldo")\n} else if t > 15 {\n    fmt.Println("mite")\n} else {\n    fmt.Println("freddo")\n}',
   'Completa `Rango(punti int) string`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   prog('func Rango(punti int) string {\n    if punti >= 90 {\n        return "oro"\n    } else if punti >= 70 {\n        return "argento"\n    } else if punti >= 50 {\n        return "bronzo"\n    }\n    return "nessuno"\n}', 'fmt.Println(Rango(75))'),
   'eq("95", Rango(95), "oro")\neq("70", Rango(70), "argento")\neq("55", Rango(55), "bronzo")\neq("10", Rango(10), "nessuno")',
   ['Parti dalla soglia più alta.', 'L\'ultimo `return` copre tutti gli altri casi.'], start=stub([('Rango(punti int) string', '""')], 'fmt.Println(Rango(75))')),
 L('04-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non):

```go
if eta >= 12 && biglietto { ... }
if !piove { ... }
```""",
   'pioggia := false\nfmt.Println(!pioggia, true && pioggia, true || pioggia)',
   'Completa `PuoEntrare(eta int, biglietto bool) bool`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   prog('func PuoEntrare(eta int, biglietto bool) bool {\n    return (eta >= 12 && biglietto) || eta >= 65\n}', 'fmt.Println(PuoEntrare(14, true))'),
   'eq("ragazzo con biglietto", PuoEntrare(14, true), true)\neq("ragazzo senza", PuoEntrare(14, false), false)\neq("bambino", PuoEntrare(8, true), false)\neq("anziano", PuoEntrare(70, false), true)',
   ['Due casi uniti da `||`.', 'Puoi restituire direttamente l\'espressione.'], start=stub([('PuoEntrare(eta int, biglietto bool) bool', 'false')], 'fmt.Println(PuoEntrare(14, true))')),
 L('05-if-init', 'if con inizializzazione',
   """L'`if` di Go può **dichiarare una variabile** prima della condizione, separata da `;`. La variabile esiste solo dentro l'`if`/`else`:

```go
if resto := n % 2; resto == 0 {
    fmt.Println("pari")
} else {
    fmt.Println("resto", resto)
}
```

Si usa moltissimo con le mappe e gli errori, come vedrai.""",
   'if d := 10 - 3; d > 5 {\n    fmt.Println("distanza grande:", d)\n}',
   'Completa `Bonus(punti, soglia int) int`: usando un `if` con inizializzazione calcola `extra := punti - soglia`; se è positivo restituisci `extra * 2`, altrimenti 0.',
   prog('func Bonus(punti, soglia int) int {\n    if extra := punti - soglia; extra > 0 {\n        return extra * 2\n    }\n    return 0\n}', 'fmt.Println(Bonus(120, 100))'),
   'eq("sopra soglia", Bonus(120, 100), 40)\neq("sotto", Bonus(80, 100), 0)\neq("uguale", Bonus(100, 100), 0)',
   ['`if extra := punti - soglia; extra > 0 {`', 'Dopo l\'`if`, `return 0`.'], start=stub([('Bonus(punti, soglia int) int', '0')], 'fmt.Println(Bonus(120, 100))')),
 L('06-switch', 'Scegliere tra tanti: switch',
   """`switch` confronta un valore con vari casi. In Go **non serve** `break`: si esegue solo il caso giusto.

```go
switch giorno {
case 6, 7:
    return "weekend"
case 1:
    return "lunedì"
default:
    return "feriale"
}
```

Uno `switch` senza valore funziona come una catena di `if`: `switch { case x > 10: ... }`.""",
   'voto := 7\nswitch {\ncase voto >= 9:\n    fmt.Println("ottimo")\ncase voto >= 6:\n    fmt.Println("buono")\ndefault:\n    fmt.Println("da rifare")\n}',
   'Completa `Valore(rarita string) int` con `switch`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.',
   prog('func Valore(rarita string) int {\n    switch rarita {\n    case "comune":\n        return 1\n    case "raro":\n        return 5\n    case "epico", "leggendario":\n        return 20\n    default:\n        return 0\n    }\n}', 'fmt.Println(Valore("raro"))'),
   'eq("comune", Valore("comune"), 1)\neq("raro", Valore("raro"), 5)\neq("leggendario", Valore("leggendario"), 20)\neq("altro", Valore("boh"), 0)',
   ['`switch rarita {` con un `case` per valore.', 'Due valori nello stesso `case` separati da virgola.'], start=stub([('Valore(rarita string) int', '-1')], 'fmt.Println(Valore("raro"))')),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `Pedaggio(eta int) int` con uno `switch` senza valore: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq("bambino", Pedaggio(6), 0)\neq("adulto", Pedaggio(30), 5)\neq("10 anni", Pedaggio(10), 5)\neq("anziano", Pedaggio(70), 2)', ['`switch { case eta < 10: ...`', 'Il caso `default` dà 5.']),
   ('Scrivi `PuoPassare(eta, monete int) bool`: vero se le monete bastano.', 'eq("bastano", PuoPassare(30, 5), true)\neq("non bastano", PuoPassare(30, 4), false)', ['`return monete >= Pedaggio(eta)`', 'Riusa `Pedaggio`.']),
   ('Scrivi `Messaggio(eta, monete int) string`: `"Passa pure"` oppure `"Ti mancano N monete"` (usa un `if` con inizializzazione per calcolare quante ne mancano).', 'eq("passa", Messaggio(30, 9), "Passa pure")\neq("mancano", Messaggio(30, 2), "Ti mancano 3 monete")', ['`if manca := Pedaggio(eta) - monete; manca > 0 {`', '`fmt.Sprintf("Ti mancano %d monete", manca)`']),
 ], prog('func Pedaggio(eta int) int {\n    switch {\n    case eta < 10:\n        return 0\n    case eta >= 65:\n        return 2\n    default:\n        return 5\n    }\n}\n\nfunc PuoPassare(eta, monete int) bool {\n    return monete >= Pedaggio(eta)\n}\n\nfunc Messaggio(eta, monete int) string {\n    if manca := Pedaggio(eta) - monete; manca > 0 {\n        return fmt.Sprintf("Ti mancano %d monete", manca)\n    }\n    return "Passa pure"\n}', 'fmt.Println(Messaggio(30, 2))'),
   start=prog('// scrivi qui le funzioni', 'fmt.Println("il ponte")')))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for classico, for come while, break, continue, cicli annidati', [
 L('01-for', 'Il ciclo for',
   """Go ha **un solo** ciclo: `for`. La forma classica ha tre parti: inizio; condizione; passo.

```go
for i := 0; i < 3; i++ {
    fmt.Println("giro", i)
}
```

`i++` aumenta di 1 (`i--` diminuisce).""",
   'for i := 1; i <= 3; i++ {\n    fmt.Println(i * 10)\n}',
   'Dentro `main`, stampa i numeri da 1 a 5, uno per riga.',
   prog(main='for i := 1; i <= 5; i++ {\n    fmt.Println(i)\n}'),
   'check("da 1 a 5", OUTPUT == "1\\n2\\n3\\n4\\n5\\n", "attesi i numeri da 1 a 5, uno per riga")',
   ['`for i := 1; i <= 5; i++ {`', 'Nel ciclo `fmt.Println(i)`.']),
 L('02-accumulatore', 'Accumulare un risultato',
   """Un **accumulatore** è una variabile che parte da un valore iniziale e si aggiorna a ogni giro:

```go
totale := 0
for i := 1; i <= 3; i++ {
    totale += i
}
// totale vale 6
```""",
   'prodotto := 1\nfor i := 1; i <= 4; i++ {\n    prodotto *= i\n}\nfmt.Println(prodotto)',
   'Completa `SommaPari(n int) int`: la somma dei numeri pari da 2 a n (usa un passo `i += 2`).',
   prog('func SommaPari(n int) int {\n    totale := 0\n    for i := 2; i <= n; i += 2 {\n        totale += i\n    }\n    return totale\n}', 'fmt.Println(SommaPari(10))'),
   'eq("fino a 10", SommaPari(10), 30)\neq("fino a 7", SommaPari(7), 12)\neq("fino a 1", SommaPari(1), 0)',
   ['Parti da `totale := 0` e da `i := 2`.', 'Il passo è `i += 2`.'], start=stub([('SommaPari(n int) int', '0')], 'fmt.Println(SommaPari(10))')),
 L('03-while', 'for come while',
   """Con solo la condizione, `for` ripete **finché** è vera (come il `while` di altri linguaggi):

```go
vite := 3
for vite > 0 {
    vite--
}
```""",
   'n := 1\nfor n < 100 {\n    n *= 2\n}\nfmt.Println(n)',
   'Completa `AnniPerRaddoppio(soldi float64) int`: ogni anno i soldi crescono del 10% (`soldi *= 1.1`); quanti anni servono per arrivare almeno al doppio?',
   prog('func AnniPerRaddoppio(soldi float64) int {\n    obiettivo := soldi * 2\n    anni := 0\n    for soldi < obiettivo {\n        soldi *= 1.1\n        anni++\n    }\n    return anni\n}', 'fmt.Println(AnniPerRaddoppio(100))'),
   'eq("da 100", AnniPerRaddoppio(100), 8)\neq("da 1", AnniPerRaddoppio(1), 8)',
   ['Salva l\'obiettivo prima del ciclo.', '`for soldi < obiettivo {`'], start=stub([('AnniPerRaddoppio(soldi float64) int', '0')], 'fmt.Println(AnniPerRaddoppio(100))')),
 L('04-break', 'Uscire: for infinito e break',
   """`for { ... }` senza condizione ripete **per sempre**: si esce con `break` (o con `return`).

```go
n := 0
for {
    n++
    if n*n > 50 {
        break
    }
}
```""",
   'tentativi := 0\nfor {\n    tentativi++\n    if tentativi == 3 {\n        break\n    }\n}\nfmt.Println(tentativi)',
   'Completa `PrimaPotenzaOltre(limite int) int`: la prima potenza di 2 (1, 2, 4, 8…) **strettamente maggiore** del limite, con un `for` infinito e `break`.',
   prog('func PrimaPotenzaOltre(limite int) int {\n    p := 1\n    for {\n        if p > limite {\n            break\n        }\n        p *= 2\n    }\n    return p\n}', 'fmt.Println(PrimaPotenzaOltre(100))'),
   'eq("100", PrimaPotenzaOltre(100), 128)\neq("8", PrimaPotenzaOltre(8), 16)\neq("0", PrimaPotenzaOltre(0), 1)',
   ['Parti da `p := 1`.', 'Controlla `p > limite` prima di raddoppiare.'], start=stub([('PrimaPotenzaOltre(limite int) int', '0')], 'fmt.Println(PrimaPotenzaOltre(100))')),
 L('05-continue', 'Saltare un giro: continue',
   """`continue` salta il resto del giro e passa al successivo:

```go
for i := 1; i <= 10; i++ {
    if i%3 == 0 {
        continue   // salta i multipli di 3
    }
    fmt.Println(i)
}
```""",
   'for i := 1; i <= 6; i++ {\n    if i%2 == 0 {\n        continue\n    }\n    fmt.Print(i, " ")\n}\nfmt.Println()',
   'Completa `FizzConta(n int) int`: quanti numeri da 1 a n **non** sono multipli né di 3 né di 5. Usa `continue` per saltare i multipli.',
   prog('func FizzConta(n int) int {\n    conta := 0\n    for i := 1; i <= n; i++ {\n        if i%3 == 0 || i%5 == 0 {\n            continue\n        }\n        conta++\n    }\n    return conta\n}', 'fmt.Println(FizzConta(15))'),
   'eq("15", FizzConta(15), 8)\neq("2", FizzConta(2), 2)\neq("0", FizzConta(0), 0)',
   ['`if i%3 == 0 || i%5 == 0 { continue }`', 'Dopo, `conta++`.'], start=stub([('FizzConta(n int) int', '0')], 'fmt.Println(FizzConta(15))')),
 L('06-annidati', 'Cicli annidati',
   """Per ogni giro del ciclo esterno, quello interno fa tutti i suoi giri:

```go
for r := 1; r <= 2; r++ {
    for c := 1; c <= 3; c++ {
        fmt.Print(r*c, " ")
    }
    fmt.Println()
}
```""",
   'for i := 1; i <= 3; i++ {\n    for j := 0; j < i; j++ {\n        fmt.Print("*")\n    }\n    fmt.Println()\n}',
   'Completa `Coppie(n int) int`: quante coppie (i, j) con `1 <= i < j <= n` esistono? Contale con due cicli annidati (j parte da i+1).',
   prog('func Coppie(n int) int {\n    conta := 0\n    for i := 1; i <= n; i++ {\n        for j := i + 1; j <= n; j++ {\n            conta++\n        }\n    }\n    return conta\n}', 'fmt.Println(Coppie(4))'),
   'eq("4", Coppie(4), 6)\neq("10", Coppie(10), 45)\neq("1", Coppie(1), 0)',
   ['Il ciclo interno: `for j := i + 1; j <= n; j++`.', 'Dentro, `conta++`.'], start=stub([('Coppie(n int) int', '0')], 'fmt.Println(Coppie(4))')),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `Fattoriale(n int) int` con un `for` classico (il fattoriale di 0 è 1).', 'eq("5!", Fattoriale(5), 120)\neq("0!", Fattoriale(0), 1)', ['Accumulatore che parte da 1.', '`for i := 2; i <= n; i++`']),
   ('Scrivi `Scale(piani int) int`: quante scale servono se ognuna sale 3 piani (usa `for` come while).', 'eq("10 piani", Scale(10), 4)\neq("9 piani", Scale(9), 3)\neq("0", Scale(0), 0)', ['`saliti, n := 0, 0`', '`for saliti < piani {`']),
   ('Scrivi `Quadrato(n int) string`: n righe di n `#` separate da `"\\n"` (senza a capo finale).', 'eq("2", Quadrato(2), "##\\n##")\neq("3", Quadrato(3), "###\\n###\\n###")\neq("0", Quadrato(0), "")', ['Costruisci la stringa con `s += "#"`.', 'Aggiungi `"\\n"` tra le righe, non dopo l\'ultima: `if r > 0 { s += "\\n" }`.']),
 ], prog('func Fattoriale(n int) int {\n    r := 1\n    for i := 2; i <= n; i++ {\n        r *= i\n    }\n    return r\n}\n\nfunc Scale(piani int) int {\n    saliti, n := 0, 0\n    for saliti < piani {\n        saliti += 3\n        n++\n    }\n    return n\n}\n\nfunc Quadrato(n int) string {\n    s := ""\n    for r := 0; r < n; r++ {\n        if r > 0 {\n            s += "\\n"\n        }\n        for c := 0; c < n; c++ {\n            s += "#"\n        }\n    }\n    return s\n}', 'fmt.Println(Quadrato(3))'),
   start=prog('// scrivi qui le funzioni', 'fmt.Println("la torre")')))

# ------------------------------------------------------------ 4
sec('Funzioni', 'parametri, più valori di ritorno, ritorni con nome, variadiche, funzioni come valori, closure', [
 L('01-func', 'Definire una funzione',
   """Una funzione indica il **tipo** di ogni parametro e del risultato. Parametri vicini dello stesso tipo si possono raggruppare:

```go
func Area(base, altezza int) int {
    return base * altezza
}
```

In Go i nomi che iniziano con la **maiuscola** sono "esportati" (visibili da altri pacchetti).""",
   'func Doppio(n int) int {\n    return n * 2\n}',
   'Scrivi `Perimetro(base, altezza int) int` per un rettangolo.',
   prog('func Perimetro(base, altezza int) int {\n    return 2 * (base + altezza)\n}', 'fmt.Println(Perimetro(3, 4))'),
   'eq("3x4", Perimetro(3, 4), 14)\neq("1x1", Perimetro(1, 1), 4)',
   ['`func Perimetro(base, altezza int) int {`', '`return 2 * (base + altezza)`'], start=prog('// scrivi qui la funzione Perimetro', 'fmt.Println("rettangoli")')),
 L('02-multipli', 'Più valori di ritorno',
   """Una funzione può restituire **più valori**, elencati tra parentesi. Chi chiama li riceve tutti insieme; `_` scarta quelli che non servono:

```go
func DivMod(a, b int) (int, int) {
    return a / b, a % b
}
q, r := DivMod(17, 5)   // 3, 2
_, r = DivMod(9, 4)     // solo il resto
```""",
   'func Scambia(a, b string) (string, string) {\n    return b, a\n}',
   'Scrivi `MinMax(numeri []int) (int, int)` che restituisce il minimo e il massimo (la lista non è vuota). `numeri[0]` è il primo elemento; `for _, n := range numeri` li scorre tutti (lo vedrai meglio con le slice).',
   prog('func MinMax(numeri []int) (int, int) {\n    min, max := numeri[0], numeri[0]\n    for _, n := range numeri {\n        if n < min {\n            min = n\n        }\n        if n > max {\n            max = n\n        }\n    }\n    return min, max\n}', 'fmt.Println(MinMax([]int{3, 9, 1}))'),
   'lo, hi := MinMax([]int{3, 9, 1, 7})\neq("minimo", lo, 1)\neq("massimo", hi, 9)\nlo, hi = MinMax([]int{5})\neq("uno solo", lo+hi, 10)',
   ['Parti da `min, max := numeri[0], numeri[0]`.', '`return min, max`'], start=stub([('MinMax(numeri []int) (int, int)', '0, 0')], 'fmt.Println(MinMax([]int{3, 9, 1}))')),
 L('03-nominati', 'Valori di ritorno con nome',
   """I valori di ritorno possono avere un **nome**: diventano variabili già pronte (con il valore zero) e un `return` da solo le restituisce.

```go
func Statistiche(a, b int) (somma, prodotto int) {
    somma = a + b
    prodotto = a * b
    return
}
```""",
   'func Dimezza(n int) (meta int, avanzo bool) {\n    meta = n / 2\n    avanzo = n%2 == 1\n    return\n}',
   'Scrivi `Conta(parole []string) (corte, lunghe int)`: quante parole hanno meno di 5 lettere e quante 5 o più (`len(p)`). Usa i ritorni con nome.',
   prog('func Conta(parole []string) (corte, lunghe int) {\n    for _, p := range parole {\n        if len(p) < 5 {\n            corte++\n        } else {\n            lunghe++\n        }\n    }\n    return\n}', 'fmt.Println(Conta([]string{"re", "drago"}))'),
   'c, l := Conta([]string{"re", "drago", "elfo", "castello"})\neq("corte", c, 2)\neq("lunghe", l, 2)',
   ['`func Conta(parole []string) (corte, lunghe int)`', 'Alla fine un `return` da solo.'], start=prog('// scrivi qui la funzione Conta', 'fmt.Println("parole")')),
 L('04-variadiche', 'Funzioni variadiche',
   """Con `...` una funzione accetta **quanti argomenti vuoi** dello stesso tipo; dentro, sono una slice:

```go
func Somma(numeri ...int) int {
    t := 0
    for _, n := range numeri {
        t += n
    }
    return t
}
Somma(1, 2, 3)        // 6
Somma()               // 0
s := []int{4, 5}
Somma(s...)           // passa una slice esistente
```""",
   'func Saluta(nomi ...string) {\n    for _, n := range nomi {\n        fmt.Println("Ciao", n)\n    }\n}',
   'Scrivi `Massimo(primo int, altri ...int) int`: il più grande tra tutti i numeri passati (almeno uno).',
   prog('func Massimo(primo int, altri ...int) int {\n    m := primo\n    for _, n := range altri {\n        if n > m {\n            m = n\n        }\n    }\n    return m\n}', 'fmt.Println(Massimo(3, 9, 2))'),
   'eq("tre numeri", Massimo(3, 9, 2), 9)\neq("uno solo", Massimo(-4), -4)\neq("da slice", Massimo(1, []int{7, 8}...), 8)',
   ['`altri` è una `[]int`.', 'Parti da `m := primo`.'], start=prog('// scrivi qui la funzione Massimo', 'fmt.Println("massimo")')),
 L('05-valori', 'Funzioni come valori',
   """Le funzioni sono **valori**: si possono salvare in variabili e passare ad altre funzioni. Il tipo si scrive così: `func(int) int`.

```go
doppio := func(n int) int { return n * 2 }
fmt.Println(doppio(4))

func Applica(f func(int) int, x int) int {
    return f(x)
}
```""",
   'quadrato := func(x int) int { return x * x }\nfmt.Println(quadrato(9))',
   'Scrivi `Mappa(numeri []int, f func(int) int) []int` che restituisce una **nuova** slice con `f` applicata a ogni numero (usa `append`).',
   prog('func Mappa(numeri []int, f func(int) int) []int {\n    r := []int{}\n    for _, n := range numeri {\n        r = append(r, f(n))\n    }\n    return r\n}', 'fmt.Println(Mappa([]int{1, 2}, func(x int) int { return x * 10 }))'),
   'eq("per 10", Mappa([]int{1, 2, 3}, func(x int) int { return x * 10 }), []int{10, 20, 30})\neq("vuota", Mappa([]int{}, func(x int) int { return x }), []int{})',
   ['Parti da `r := []int{}`.', '`r = append(r, f(n))`'], start=stub([('Mappa(numeri []int, f func(int) int) []int', 'nil')], 'fmt.Println(Mappa([]int{1, 2}, func(x int) int { return x * 10 }))')),
 L('06-closure', 'Closure: funzioni che ricordano',
   """Una funzione creata dentro un'altra **ricorda** le variabili intorno a sé (*closure*), anche dopo che la funzione esterna è finita:

```go
func Contatore() func() int {
    n := 0
    return func() int {
        n++
        return n
    }
}
c := Contatore()
c()   // 1
c()   // 2
```""",
   'func Moltiplicatore(k int) func(int) int {\n    return func(x int) int { return x * k }\n}',
   'Scrivi `Salvadanaio() func(int) int`: restituisce una funzione che aggiunge l\'importo al totale (che parte da 0) e restituisce il totale aggiornato.',
   prog('func Salvadanaio() func(int) int {\n    totale := 0\n    return func(importo int) int {\n        totale += importo\n        return totale\n    }\n}', 'metti := Salvadanaio()\nfmt.Println(metti(5))'),
   'a := Salvadanaio()\neq("primo", a(5), 5)\neq("secondo", a(10), 15)\nb := Salvadanaio()\neq("indipendente", b(1), 1)',
   ['`totale := 0` fuori dalla funzione interna.', 'La funzione interna fa `totale += importo`.'], start=stub([('Salvadanaio() func(int) int', 'nil')], 'metti := Salvadanaio()\nfmt.Println(metti)')),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni.', [
   ('Scrivi `Converti(c float64) (f float64, gelo bool)`: i gradi Fahrenheit (C × 9 / 5 + 32) e se la temperatura è sotto zero.', 'f, g := Converti(37)\neq("37", f, 98.6)\neq("non gelo", g, false)\n_, g = Converti(-3)\neq("gelo", g, true)', ['Ritorni con nome `f` e `gelo`.', '`f = c*9/5 + 32`']),
   ('Scrivi `Media(numeri ...float64) float64` (0 se non ci sono numeri).', 'eq("tre", Media(1, 2, 6), 3.0)\neq("nessuno", Media(), 0.0)', ['Controlla `len(numeri) == 0`.', 'Dividi per `float64(len(numeri))`.']),
   ('Scrivi `Componi(f, g func(float64) float64) func(float64) float64`: una funzione che applica prima `f` e poi `g`.', 'piu1 := func(x float64) float64 { return x + 1 }\nper10 := func(x float64) float64 { return x * 10 }\neq("componi", Componi(piu1, per10)(2), 30.0)', ['Restituisci `func(x float64) float64 { ... }`.', 'Dentro: `return g(f(x))`.']),
 ], prog('func Converti(c float64) (f float64, gelo bool) {\n    f = c*9/5 + 32\n    gelo = c < 0\n    return\n}\n\nfunc Media(numeri ...float64) float64 {\n    if len(numeri) == 0 {\n        return 0\n    }\n    t := 0.0\n    for _, n := range numeri {\n        t += n\n    }\n    return t / float64(len(numeri))\n}\n\nfunc Componi(f, g func(float64) float64) func(float64) float64 {\n    return func(x float64) float64 {\n        return g(f(x))\n    }\n}', 'fmt.Println(Media(1, 2, 6))'),
   start=prog('// scrivi qui le funzioni', 'fmt.Println("alchimia")')))

# ------------------------------------------------------------ 5
sec('Stringhe', 'len e byte, pacchetto strings, Split e Join, rune, Builder, strconv', [
 L('01-len', 'Lunghezza e pezzi',
   """`len(s)` dà la lunghezza in **byte**; `s[a:b]` prende un pezzo (da a incluso a b escluso). Per le lettere senza accenti un byte è una lettera.

```go
s := "pixel"
len(s)     // 5
s[0:3]     // "pix"
s[3:]      // "el"
s[:2]      // "pi"
```""",
   's := "Leonardo"\nfmt.Println(len(s), s[:3], s[len(s)-2:])',
   'Scrivi `Codice(nome string) string`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   prog('func Codice(nome string) string {\n    return nome[:3] + nome[len(nome)-2:]\n}', 'fmt.Println(Codice("Leonardo"))'),
   'eq("Leonardo", Codice("Leonardo"), "Leodo")\neq("Pixel", Codice("Pixel"), "Pixel")',
   ['Le prime 3: `nome[:3]`.', 'Le ultime 2: `nome[len(nome)-2:]`.'], start=stub([('Codice(nome string) string', '""')], 'fmt.Println(Codice("Leonardo"))')),
 L('02-strings', 'Il pacchetto strings',
   """Il pacchetto `strings` ha tutto per lavorare con il testo:

```go
strings.ToUpper("ciao")             // "CIAO"
strings.TrimSpace("  ciao ")        // "ciao"
strings.Contains("banana", "nan")   // true
strings.Repeat("ah", 3)             // "ahahah"
strings.Count("banana", "a")        // 3
```""",
   'fmt.Println(strings.ToUpper(strings.TrimSpace("  drago  ")))',
   'Scrivi `Pulisci(nome string) string`: toglie gli spazi ai lati e mette tutto in minuscolo, tranne la **prima lettera** in maiuscolo (`"  aDA "` → `"Ada"`; il nome non è vuoto).',
   prog('func Pulisci(nome string) string {\n    s := strings.ToLower(strings.TrimSpace(nome))\n    return strings.ToUpper(s[:1]) + s[1:]\n}', 'fmt.Println(Pulisci("  aDA "))', ('fmt', 'strings')),
   'eq("aDA", Pulisci("  aDA "), "Ada")\neq("bob", Pulisci("bob"), "Bob")',
   ['Prima `strings.TrimSpace`, poi `strings.ToLower`.', '`strings.ToUpper(s[:1]) + s[1:]`'], start=stub([('Pulisci(nome string) string', '""')], 'fmt.Println(Pulisci("  aDA "))', ('fmt', 'strings'))),
 L('03-split-join', 'Spezzare e unire',
   """- `strings.Fields(s)` spezza sugli spazi (anche multipli) → `[]string`
- `strings.Split(s, ",")` spezza su un separatore
- `strings.Join(parti, "-")` unisce

```go
strings.Fields("  a  b c ")         // ["a" "b" "c"]
strings.Join([]string{"x", "y"}, ", ")  // "x, y"
```""",
   'fmt.Println(strings.Split("rosso,verde,blu", ","))',
   'Scrivi `Slug(titolo string) string`: minuscolo e parole unite da trattini (`"Il Drago  Rosso"` → `"il-drago-rosso"`).',
   prog('func Slug(titolo string) string {\n    return strings.Join(strings.Fields(strings.ToLower(titolo)), "-")\n}', 'fmt.Println(Slug("Il Drago Rosso"))', ('fmt', 'strings')),
   'eq("titolo", Slug("Il Drago  Rosso"), "il-drago-rosso")\neq("spazi", Slug("  Bit Farm "), "bit-farm")',
   ['`strings.Fields` ignora gli spazi in più.', '`strings.Join(..., "-")`'], start=stub([('Slug(titolo string) string', '""')], 'fmt.Println(Slug("Il Drago Rosso"))', ('fmt', 'strings'))),
 L('04-rune', 'Lettere vere: rune',
   """Le lettere accentate occupano **più byte**: `len("città")` è 6! Per contare le lettere si usano le **rune** (i caratteri Unicode). `range` su una stringa dà proprio le rune:

```go
for i, r := range "città" {
    fmt.Println(i, string(r))
}
len([]rune("città"))   // 5
```

Una singola runa si scrive tra apici: `'a'`.""",
   'parola := "perché"\nfmt.Println(len(parola), len([]rune(parola)))',
   'Scrivi `Vocali(s string) int`: quante vocali (`aeiou`, minuscole, anche accentate `àèéìòù`) contiene, scorrendo le rune con `range` e usando `strings.ContainsRune`.',
   prog('func Vocali(s string) int {\n    n := 0\n    for _, r := range s {\n        if strings.ContainsRune("aeiouàèéìòù", r) {\n            n++\n        }\n    }\n    return n\n}', 'fmt.Println(Vocali("perché"))', ('fmt', 'strings')),
   'eq("perché", Vocali("perché"), 2)\neq("città", Vocali("città"), 2)\neq("brr", Vocali("brr"), 0)',
   ['`for _, r := range s {`', '`strings.ContainsRune("aeiouàèéìòù", r)`'], start=stub([('Vocali(s string) int', '0')], 'fmt.Println(Vocali("perché"))', ('fmt', 'strings'))),
 L('05-builder', 'Costruire testo: strings.Builder',
   """Unire stringhe con `+` in un ciclo crea ogni volta una stringa nuova. `strings.Builder` è il modo efficiente:

```go
var b strings.Builder
for i := 0; i < 3; i++ {
    b.WriteString("ab")
}
b.WriteRune('!')
s := b.String()   // "ababab!"
```""",
   'var b strings.Builder\nb.WriteString("ciao")\nb.WriteRune(\'!\')\nfmt.Println(b.String())',
   'Scrivi `Rovescia(s string) string` che rovescia una stringa **anche con le lettere accentate**: converti in `[]rune`, poi scorri dall\'ultima con un `strings.Builder`.',
   prog('func Rovescia(s string) string {\n    r := []rune(s)\n    var b strings.Builder\n    for i := len(r) - 1; i >= 0; i-- {\n        b.WriteRune(r[i])\n    }\n    return b.String()\n}', 'fmt.Println(Rovescia("città"))', ('fmt', 'strings')),
   'eq("città", Rovescia("città"), "àttic")\neq("pixel", Rovescia("pixel"), "lexip")\neq("vuota", Rovescia(""), "")',
   ['`r := []rune(s)`', '`for i := len(r) - 1; i >= 0; i--` con `b.WriteRune(r[i])`.'], start=stub([('Rovescia(s string) string', '""')], 'fmt.Println(Rovescia("città"))', ('fmt', 'strings'))),
 L('06-strconv', 'Da testo a numero: strconv',
   """Il pacchetto `strconv` converte tra testo e numeri:

```go
n, err := strconv.Atoi("42")    // 42, nil
_, err = strconv.Atoi("ciao")   // err != nil
s := strconv.Itoa(7)            // "7"
```

`Atoi` restituisce due valori: il numero e un **errore** (`nil` se è andato tutto bene).""",
   'n, err := strconv.Atoi("12")\nfmt.Println(n*2, err)',
   'Scrivi `SommaTesto(s string) int`: somma i numeri separati da spazi in `s`, **ignorando** le parole che non sono numeri.',
   prog('func SommaTesto(s string) int {\n    t := 0\n    for _, p := range strings.Fields(s) {\n        if n, err := strconv.Atoi(p); err == nil {\n            t += n\n        }\n    }\n    return t\n}', 'fmt.Println(SommaTesto("3 mele e 4 pere"))', ('fmt', 'strconv', 'strings')),
   'eq("frase", SommaTesto("3 mele e 4 pere"), 7)\neq("negativi", SommaTesto("10 -2 x"), 8)\neq("niente", SommaTesto("nessun numero"), 0)',
   ['`for _, p := range strings.Fields(s)`', '`if n, err := strconv.Atoi(p); err == nil { t += n }`'], start=stub([('SommaTesto(s string) int', '0')], 'fmt.Println(SommaTesto("3 mele e 4 pere"))', ('fmt', 'strconv', 'strings'))),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `Acronimo(frase string) string`: le iniziali delle parole, in maiuscolo.', 'eq("PNG", Acronimo("portable network graphics"), "PNG")\neq("spazi", Acronimo("  ciao  mondo "), "CM")', ['`strings.Fields(frase)` e `p[:1]` di ogni parola.', 'Alla fine `strings.ToUpper`.']),
   ('Scrivi `Palindroma(s string) bool`: vera se, senza spazi e in minuscolo, si legge uguale al contrario.', 'eq("anna", Palindroma("Anna"), true)\neq("frase", Palindroma("I topi non avevano nipoti"), true)\neq("no", Palindroma("pixel"), false)', ['`p := strings.ReplaceAll(strings.ToLower(s), " ", "")`', 'Confronta le rune dai due lati, o usa una funzione che rovescia.']),
   ('Scrivi `Censura(frase, parola string) string`: ogni occorrenza della parola diventa tanti `*` quante sono le sue lettere.', 'eq("bug", Censura("un bug e un altro bug", "bug"), "un *** e un altro ***")\neq("niente", Censura("tutto ok", "bug"), "tutto ok")', ['`strings.ReplaceAll(frase, parola, ...)`', '`strings.Repeat("*", len([]rune(parola)))`']),
 ], prog('func Acronimo(frase string) string {\n    var b strings.Builder\n    for _, p := range strings.Fields(frase) {\n        b.WriteString(p[:1])\n    }\n    return strings.ToUpper(b.String())\n}\n\nfunc Palindroma(s string) bool {\n    r := []rune(strings.ReplaceAll(strings.ToLower(s), " ", ""))\n    for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {\n        if r[i] != r[j] {\n            return false\n        }\n    }\n    return true\n}\n\nfunc Censura(frase, parola string) string {\n    return strings.ReplaceAll(frase, parola, strings.Repeat("*", len([]rune(parola))))\n}', 'fmt.Println(Acronimo("portable network graphics"))', ('fmt', 'strings')),
   start=prog('// scrivi qui le funzioni', 'fmt.Println(strings.ToUpper("pergamene"))', ('fmt', 'strings'))))

# ------------------------------------------------------------ 6
sec('Slice', 'array e slice, append, sotto-slice, range, make, ordinare', [
 L('01-slice', 'Array e slice',
   """Un **array** ha una lunghezza fissa che fa parte del tipo (`[3]int`). Quasi sempre però si usano le **slice**, che possono crescere:

```go
zaino := []string{"spada", "pozione", "mappa"}
zaino[0]          // "spada"
zaino[len(zaino)-1]  // "mappa"
len(zaino)        // 3
zaino[1] = "scudo"
```""",
   'numeri := []int{4, 8, 15}\nfmt.Println(numeri[1], len(numeri))',
   'Scrivi `Ultimo(lista []string) string`: l\'ultimo elemento, oppure `""` se la slice è vuota.',
   prog('func Ultimo(lista []string) string {\n    if len(lista) == 0 {\n        return ""\n    }\n    return lista[len(lista)-1]\n}', 'fmt.Println(Ultimo([]string{"a", "b"}))'),
   'eq("pianeti", Ultimo([]string{"Mercurio", "Venere", "Terra"}), "Terra")\neq("vuota", Ultimo(nil), "")',
   ['Controlla `len(lista) == 0`.', 'L\'ultimo è `lista[len(lista)-1]`.'], start=stub([('Ultimo(lista []string) string', '"?"')], 'fmt.Println(Ultimo([]string{"a", "b"}))')),
 L('02-append', 'Aggiungere: append',
   """`append` aggiunge elementi in fondo e **restituisce** la slice aggiornata: va sempre riassegnata.

```go
var lista []int          // vuota (nil)
lista = append(lista, 1)
lista = append(lista, 2, 3)
altra := []int{9}
lista = append(lista, altra...)
```""",
   'p := []int{1, 2}\np = append(p, 3)\nfmt.Println(p, len(p))',
   'Scrivi `Pari(numeri []int) []int`: una nuova slice con solo i numeri pari.',
   prog('func Pari(numeri []int) []int {\n    r := []int{}\n    for _, n := range numeri {\n        if n%2 == 0 {\n            r = append(r, n)\n        }\n    }\n    return r\n}', 'fmt.Println(Pari([]int{1, 2, 3, 4}))'),
   'eq("pari", Pari([]int{1, 2, 3, 4, 6}), []int{2, 4, 6})\neq("nessuno", Pari([]int{1, 3}), []int{})',
   ['Parti da `r := []int{}`.', '`r = append(r, n)`: ricorda di riassegnare!'], start=stub([('Pari(numeri []int) []int', 'nil')], 'fmt.Println(Pari([]int{1, 2, 3, 4}))')),
 L('03-sottoslice', 'Pezzi di slice',
   """Come con le stringhe, `s[a:b]` prende un pezzo. Attenzione: il pezzo **condivide** la memoria con l'originale (modificarlo modifica anche l'altra!).

```go
n := []int{10, 20, 30, 40}
n[1:3]   // [20 30]
n[:2]    // [10 20]
n[2:]    // [30 40]
```""",
   'n := []int{1, 2, 3, 4, 5}\nfmt.Println(n[:2], n[3:])',
   'Scrivi `Ruota(s []int, k int) []int`: sposta i primi k elementi in fondo (`[1 2 3 4]` con k=1 → `[2 3 4 1]`). Crea una **nuova** slice con `append`.',
   prog('func Ruota(s []int, k int) []int {\n    r := []int{}\n    r = append(r, s[k:]...)\n    return append(r, s[:k]...)\n}', 'fmt.Println(Ruota([]int{1, 2, 3, 4}, 1))'),
   'o := []int{1, 2, 3, 4}\neq("ruota 1", Ruota(o, 1), []int{2, 3, 4, 1})\neq("ruota 3", Ruota(o, 3), []int{4, 1, 2, 3})\neq("originale intatto", o, []int{1, 2, 3, 4})',
   ['Prima `s[k:]`, poi `s[:k]`.', 'Parti da una slice nuova: `r := []int{}`.'], start=stub([('Ruota(s []int, k int) []int', 'nil')], 'fmt.Println(Ruota([]int{1, 2, 3, 4}, 1))')),
 L('04-range', 'Scorrere: range',
   """`for i, v := range s` dà l'**indice** e il **valore**. Se uno non serve, si usa `_`:

```go
for i, nome := range nomi {
    fmt.Println(i+1, nome)
}
for _, v := range voti { ... }
```""",
   'for i, c := range []string{"oro", "argento"} {\n    fmt.Println(i+1, c)\n}',
   'Scrivi `Posizione(lista []string, cercato string) int`: l\'indice del primo elemento uguale a `cercato`, oppure -1.',
   prog('func Posizione(lista []string, cercato string) int {\n    for i, v := range lista {\n        if v == cercato {\n            return i\n        }\n    }\n    return -1\n}', 'fmt.Println(Posizione([]string{"a", "b"}, "b"))'),
   'eq("trovato", Posizione([]string{"re", "elfo", "orco"}, "orco"), 2)\neq("assente", Posizione([]string{"re"}, "drago"), -1)',
   ['`for i, v := range lista`', 'Appena lo trovi, `return i`.'], start=stub([('Posizione(lista []string, cercato string) int', '-2')], 'fmt.Println(Posizione([]string{"a", "b"}, "b"))')),
 L('05-make', 'Slice già pronte: make',
   """`make([]T, n)` crea una slice di n elementi con il **valore zero** (0, `""`, `false`). Utile quando sai già quanti elementi servono:

```go
quadrati := make([]int, 5)
for i := range quadrati {
    quadrati[i] = i * i
}
```

Una slice di slice è una **griglia**: `[][]int`.""",
   'g := make([]bool, 3)\ng[1] = true\nfmt.Println(g)',
   'Scrivi `Griglia(righe, colonne int) [][]int` dove ogni cella vale `riga * colonne + colonna` (con `make`).',
   prog('func Griglia(righe, colonne int) [][]int {\n    g := make([][]int, righe)\n    for r := range g {\n        g[r] = make([]int, colonne)\n        for c := range g[r] {\n            g[r][c] = r*colonne + c\n        }\n    }\n    return g\n}', 'fmt.Println(Griglia(2, 3))'),
   'eq("2x3", Griglia(2, 3), [][]int{{0, 1, 2}, {3, 4, 5}})\neq("righe", len(Griglia(4, 1)), 4)',
   ['`g := make([][]int, righe)` e poi ogni riga `make([]int, colonne)`.', '`g[r][c] = r*colonne + c`'], start=stub([('Griglia(righe, colonne int) [][]int', 'nil')], 'fmt.Println(Griglia(2, 3))')),
 L('06-sort', 'Ordinare: il pacchetto sort',
   """- `sort.Ints(s)` / `sort.Strings(s)` ordinano **sul posto** (modificano la slice)
- `sort.Slice(s, func(i, j int) bool { ... })` ordina con un criterio: la funzione dice se l'elemento i va **prima** del j

```go
parole := []string{"kiwi", "fico", "banana"}
sort.Slice(parole, func(i, j int) bool {
    return len(parole[i]) < len(parole[j])
})
```""",
   'n := []int{5, 20, 3}\nsort.Ints(n)\nfmt.Println(n)',
   'Scrivi `Podio(punteggi []int) []int`: i 3 punteggi più alti dal più alto, **senza modificare** l\'originale (copiala prima con `append([]int{}, punteggi...)`).',
   prog('func Podio(punteggi []int) []int {\n    c := append([]int{}, punteggi...)\n    sort.Slice(c, func(i, j int) bool { return c[i] > c[j] })\n    return c[:3]\n}', 'fmt.Println(Podio([]int{40, 90, 10, 70}))', ('fmt', 'sort')),
   'p := []int{40, 90, 10, 70, 85}\neq("podio", Podio(p), []int{90, 85, 70})\neq("originale intatto", p, []int{40, 90, 10, 70, 85})',
   ['Copia: `c := append([]int{}, punteggi...)`.', 'Ordina decrescente con `c[i] > c[j]` e prendi `c[:3]`.'], start=stub([('Podio(punteggi []int) []int', 'nil')], 'fmt.Println(Podio([]int{40, 90, 10, 70}))', ('fmt', 'sort'))),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Scrivi `AggiungiUnico(lista []string, oggetto string) []string`: aggiunge l\'oggetto solo se non c\'è già.', 'eq("aggiunto", AggiungiUnico([]string{"a"}, "b"), []string{"a", "b"})\neq("doppione", AggiungiUnico([]string{"a"}, "a"), []string{"a"})', ['Scorri con `range` e restituisci subito `lista` se lo trovi.', 'Altrimenti `return append(lista, oggetto)`.']),
   ('Scrivi `Togli(lista []string, i int) []string`: una **nuova** slice senza l\'elemento in posizione i.', 'o := []string{"a", "b", "c"}\neq("togli 1", Togli(o, 1), []string{"a", "c"})\neq("originale", o, []string{"a", "b", "c"})', ['Parti da una slice nuova.', '`append(append(r, lista[:i]...), lista[i+1:]...)`']),
   ('Scrivi `PerLunghezza(parole []string) []string`: una copia ordinata per lunghezza e, a parità, in ordine alfabetico.', 'eq("ordinate", PerLunghezza([]string{"orco", "re", "elfo", "su"}), []string{"re", "su", "elfo", "orco"})', ['Copia con `append([]string{}, parole...)`.', 'Nel `sort.Slice`: se le lunghezze sono diverse confrontale, altrimenti `c[i] < c[j]`.']),
 ], prog('func AggiungiUnico(lista []string, oggetto string) []string {\n    for _, x := range lista {\n        if x == oggetto {\n            return lista\n        }\n    }\n    return append(lista, oggetto)\n}\n\nfunc Togli(lista []string, i int) []string {\n    r := []string{}\n    r = append(r, lista[:i]...)\n    return append(r, lista[i+1:]...)\n}\n\nfunc PerLunghezza(parole []string) []string {\n    c := append([]string{}, parole...)\n    sort.Slice(c, func(i, j int) bool {\n        if len(c[i]) != len(c[j]) {\n            return len(c[i]) < len(c[j])\n        }\n        return c[i] < c[j]\n    })\n    return c\n}', 'fmt.Println(PerLunghezza([]string{"orco", "re"}))', ('fmt', 'sort')),
   start=prog('// scrivi qui le funzioni', 'fmt.Println(sort.IntsAreSorted([]int{1, 2}))', ('fmt', 'sort'))))

# ------------------------------------------------------------ 7
sec('Mappe', 'map, chiave mancante e ok, delete, range e ordine, contare', [
 L('01-map', 'Creare una mappa',
   """Una **mappa** associa chiavi e valori dello stesso tipo: `map[string]int`.

```go
prezzi := map[string]int{"spada": 50, "arco": 70}
prezzi["scudo"] = 30      // aggiunge
prezzi["spada"] += 5      // modifica
fmt.Println(len(prezzi))  // 3
```

Una mappa vuota si crea con `map[string]int{}` o `make(map[string]int)`.""",
   'capitali := map[string]string{"Italia": "Roma"}\ncapitali["Francia"] = "Parigi"\nfmt.Println(capitali["Francia"])',
   'Scrivi `Drago() map[string]int`: crea la mappa con `"vita": 100` e `"forza": 12`, poi togli 30 alla vita e aggiungi `"livello": 5`; restituiscila.',
   prog('func Drago() map[string]int {\n    d := map[string]int{"vita": 100, "forza": 12}\n    d["vita"] -= 30\n    d["livello"] = 5\n    return d\n}', 'fmt.Println(Drago())'),
   'eq("drago", Drago(), map[string]int{"vita": 70, "forza": 12, "livello": 5})',
   ['`d := map[string]int{"vita": 100, "forza": 12}`', '`d["vita"] -= 30` e `d["livello"] = 5`.'], start=stub([('Drago() map[string]int', 'nil')], 'fmt.Println(Drago())')),
 L('02-ok', 'Chiavi che mancano: v, ok',
   """Leggere una chiave che manca dà il **valore zero** (0, `""`), senza errori. Per sapere se c'era davvero si usa la forma con due valori:

```go
v, ok := prezzi["arco"]
if !ok {
    fmt.Println("non c'è")
}
```

Spesso insieme all'`if` con inizializzazione: `if v, ok := m[k]; ok { ... }`.""",
   'm := map[string]int{"mela": 0}\n_, c1 := m["mela"]\n_, c2 := m["pera"]\nfmt.Println(m["pera"], c1, c2)',
   'Scrivi `Prezzo(listino map[string]int, oggetto string) (int, bool)`: il prezzo e `true`, oppure `-1` e `false` se l\'oggetto manca.',
   prog('func Prezzo(listino map[string]int, oggetto string) (int, bool) {\n    if v, ok := listino[oggetto]; ok {\n        return v, true\n    }\n    return -1, false\n}', 'fmt.Println(Prezzo(map[string]int{"spada": 50}, "arco"))'),
   'l := map[string]int{"spada": 50, "sasso": 0}\np, ok := Prezzo(l, "spada")\neq("presente", p, 50)\ncheck("ok presente", ok)\np, ok = Prezzo(l, "sasso")\neq("gratis ma presente", p, 0)\ncheck("ok gratis", ok, "un prezzo 0 è comunque presente")\np, ok = Prezzo(l, "arco")\neq("assente", p, -1)\ncheck("non ok", !ok)',
   ['`if v, ok := listino[oggetto]; ok {`', 'Un prezzo 0 non vuol dire "mancante": usa `ok`.'], start=stub([('Prezzo(listino map[string]int, oggetto string) (int, bool)', '0, false')], 'fmt.Println(Prezzo(map[string]int{"spada": 50}, "arco"))')),
 L('03-delete', 'Togliere: delete',
   """`delete(m, chiave)` toglie una chiave (se non c'è, non succede niente). Le mappe si passano "per riferimento": una funzione che le modifica cambia l'originale.

```go
delete(prezzi, "spada")
```""",
   'm := map[string]int{"a": 1, "b": 2}\ndelete(m, "a")\nfmt.Println(len(m))',
   'Scrivi `Vendi(inventario map[string]int, oggetto string) bool`: se l\'oggetto c\'è ne toglie uno (e cancella la chiave quando arriva a 0) e restituisce `true`; altrimenti `false`.',
   prog('func Vendi(inventario map[string]int, oggetto string) bool {\n    n, ok := inventario[oggetto]\n    if !ok {\n        return false\n    }\n    if n <= 1 {\n        delete(inventario, oggetto)\n    } else {\n        inventario[oggetto] = n - 1\n    }\n    return true\n}', 'inv := map[string]int{"mela": 2}\nfmt.Println(Vendi(inv, "mela"), inv)'),
   'inv := map[string]int{"mela": 2, "pera": 1}\ncheck("venduta mela", Vendi(inv, "mela"))\neq("una mela", inv["mela"], 1)\ncheck("venduta pera", Vendi(inv, "pera"))\n_, c := inv["pera"]\ncheck("pera cancellata", !c, "a 0 la chiave va tolta con delete")\ncheck("niente arco", !Vendi(inv, "arco"))',
   ['`n, ok := inventario[oggetto]`', 'Se `n <= 1` usa `delete`, altrimenti `inventario[oggetto] = n - 1`.'], start=stub([('Vendi(inventario map[string]int, oggetto string) bool', 'false')], 'inv := map[string]int{"mela": 2}\nfmt.Println(Vendi(inv, "mela"), inv)')),
 L('04-range', 'Scorrere una mappa (e il suo ordine)',
   """`for k, v := range m` scorre chiavi e valori, ma in **ordine casuale**! Per un ordine preciso si raccolgono le chiavi in una slice e si ordinano:

```go
chiavi := []string{}
for k := range m {
    chiavi = append(chiavi, k)
}
sort.Strings(chiavi)
```""",
   'voti := map[string]int{"Ada": 9, "Bob": 6}\ntot := 0\nfor _, v := range voti {\n    tot += v\n}\nfmt.Println(tot)',
   'Scrivi `Promossi(voti map[string]int) []string`: i nomi con voto almeno 6, in ordine alfabetico.',
   prog('func Promossi(voti map[string]int) []string {\n    r := []string{}\n    for nome, v := range voti {\n        if v >= 6 {\n            r = append(r, nome)\n        }\n    }\n    sort.Strings(r)\n    return r\n}', 'fmt.Println(Promossi(map[string]int{"Zoe": 7, "Ada": 6}))', ('fmt', 'sort')),
   'eq("promossi", Promossi(map[string]int{"Zoe": 7, "Bob": 5, "Ada": 6, "Cid": 10}), []string{"Ada", "Cid", "Zoe"})\neq("nessuno", Promossi(map[string]int{"Bob": 2}), []string{})',
   ['Raccogli i nomi con `append`.', 'Poi `sort.Strings(r)`.'], start=stub([('Promossi(voti map[string]int) []string', 'nil')], 'fmt.Println(Promossi(map[string]int{"Zoe": 7, "Ada": 6}))', ('fmt', 'sort'))),
 L('05-contare', 'Contare con una mappa',
   """Visto che le chiavi mancanti valgono 0, contare è facilissimo:

```go
conta := map[string]int{}
for _, p := range parole {
    conta[p]++
}
```

I valori possono essere anche slice: `map[string][]string` raggruppa.""",
   'c := map[rune]int{}\nfor _, r := range "mamma" {\n    c[r]++\n}\nfmt.Println(c[\'m\'], c[\'a\'])',
   'Scrivi `ContaParole(frase string) map[string]int`: parola (minuscola) → quante volte compare.',
   prog('func ContaParole(frase string) map[string]int {\n    c := map[string]int{}\n    for _, p := range strings.Fields(strings.ToLower(frase)) {\n        c[p]++\n    }\n    return c\n}', 'fmt.Println(ContaParole("il gatto e il topo"))', ('fmt', 'strings')),
   'eq("conteggi", ContaParole("Il gatto e il topo"), map[string]int{"il": 2, "gatto": 1, "e": 1, "topo": 1})',
   ['`c := map[string]int{}`', 'Per ogni parola `c[p]++`.'], start=stub([('ContaParole(frase string) map[string]int', 'nil')], 'fmt.Println(ContaParole("il gatto e il topo"))', ('fmt', 'strings'))),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in mappe.', [
   ('Scrivi `PerIniziale(nomi []string) map[string][]string`: iniziale → nomi con quell\'iniziale, nell\'ordine originale.', 'eq("gruppi", PerIniziale([]string{"Ada", "Bob", "Alan"}), map[string][]string{"A": {"Ada", "Alan"}, "B": {"Bob"}})', ['`g[n[:1]] = append(g[n[:1]], n)`', 'Una slice nil si può usare con `append`.']),
   ('Scrivi `PiuFrequente(oggetti []string) string`: il più presente (a parità, il primo in ordine alfabetico).', 'eq("frequente", PiuFrequente([]string{"b", "a", "b", "a", "c"}), "a")\neq("uno", PiuFrequente([]string{"z"}), "z")', ['Conta in una mappa, poi scorrila.', 'Aggiorna il migliore se ha più conteggi, o gli stessi ma un nome minore.']),
   ('Scrivi `Mancanti(richiesti, posseduti []string) []string`: i richiesti che non possiedi, in ordine alfabetico e senza doppioni.', 'eq("mancanti", Mancanti([]string{"mappa", "corda", "torcia", "mappa"}, []string{"corda"}), []string{"mappa", "torcia"})', ['Metti i posseduti in una `map[string]bool`.', 'Usa un\'altra mappa per evitare doppioni, poi `sort.Strings`.']),
 ], prog('func PerIniziale(nomi []string) map[string][]string {\n    g := map[string][]string{}\n    for _, n := range nomi {\n        g[n[:1]] = append(g[n[:1]], n)\n    }\n    return g\n}\n\nfunc PiuFrequente(oggetti []string) string {\n    c := map[string]int{}\n    for _, o := range oggetti {\n        c[o]++\n    }\n    best := ""\n    for o, n := range c {\n        if best == "" || n > c[best] || (n == c[best] && o < best) {\n            best = o\n        }\n    }\n    return best\n}\n\nfunc Mancanti(richiesti, posseduti []string) []string {\n    ho := map[string]bool{}\n    for _, p := range posseduti {\n        ho[p] = true\n    }\n    r := []string{}\n    for _, x := range richiesti {\n        if !ho[x] {\n            ho[x] = true\n            r = append(r, x)\n        }\n    }\n    sort.Strings(r)\n    return r\n}', 'fmt.Println(PiuFrequente([]string{"b", "a"}))', ('fmt', 'sort')),
   start=prog('// scrivi qui le funzioni', 'fmt.Println(sort.StringsAreSorted([]string{"a"}))', ('fmt', 'sort'))))

# ------------------------------------------------------------ 8
sec('Struct e metodi', 'struct, metodi, puntatori, ricevitori puntatore, costruttori, embedding', [
 L('01-struct', 'Struct: dati insieme',
   """Una **struct** raggruppa campi con nome. Si dichiara con `type` e si crea con un letterale:

```go
type Eroe struct {
    Nome string
    Vita int
}

ada := Eroe{Nome: "Ada", Vita: 100}
ada.Vita -= 10
fmt.Println(ada.Nome)
```

I campi non indicati prendono il valore zero.""",
   'type Punto struct {\n    X, Y int\n}\n\np := Punto{X: 3, Y: 4}\nfmt.Println(p.X + p.Y)',
   'Dichiara la struct `Pozione` con i campi `Nome string` e `Potenza int`, e scrivi `Piu(a, b Pozione) Pozione` che restituisce la pozione più potente (a parità, `a`).',
   prog('type Pozione struct {\n    Nome    string\n    Potenza int\n}\n\nfunc Piu(a, b Pozione) Pozione {\n    if b.Potenza > a.Potenza {\n        return b\n    }\n    return a\n}', 'fmt.Println(Piu(Pozione{"cura", 20}, Pozione{"forza", 30}))'),
   'a := Pozione{Nome: "cura", Potenza: 20}\nb := Pozione{Nome: "forza", Potenza: 30}\neq("più forte", Piu(a, b).Nome, "forza")\neq("parità", Piu(a, Pozione{Nome: "x", Potenza: 20}).Nome, "cura")',
   ['`type Pozione struct { Nome string; Potenza int }` (su righe diverse).', 'Confronta `b.Potenza > a.Potenza`.'], start=prog('// scrivi qui la struct Pozione e la funzione Piu', 'fmt.Println("pozioni")')),
 L('02-metodi', 'Metodi',
   """Un **metodo** è una funzione legata a un tipo: il **ricevitore** si scrive prima del nome.

```go
func (e Eroe) Descrivi() string {
    return fmt.Sprintf("%s (%d PV)", e.Nome, e.Vita)
}
ada.Descrivi()
```""",
   'type Rettangolo struct{ B, H int }\n\nfunc (r Rettangolo) Area() int { return r.B * r.H }',
   'Data la struct `Rettangolo`, scrivi i metodi `Area() int`, `Perimetro() int` e `Quadrato() bool` (vero se i lati sono uguali).',
   prog('type Rettangolo struct {\n    B, H int\n}\n\nfunc (r Rettangolo) Area() int {\n    return r.B * r.H\n}\n\nfunc (r Rettangolo) Perimetro() int {\n    return 2 * (r.B + r.H)\n}\n\nfunc (r Rettangolo) Quadrato() bool {\n    return r.B == r.H\n}', 'fmt.Println(Rettangolo{3, 4}.Area())'),
   'r := Rettangolo{B: 3, H: 4}\neq("area", r.Area(), 12)\neq("perimetro", r.Perimetro(), 14)\neq("non quadrato", r.Quadrato(), false)\neq("quadrato", Rettangolo{B: 2, H: 2}.Quadrato(), true)',
   ['`func (r Rettangolo) Area() int {`', 'Dentro il metodo usi `r.B` e `r.H`.'], start=prog('type Rettangolo struct {\n    B, H int\n}\n\n// scrivi qui i metodi', 'fmt.Println(Rettangolo{3, 4})')),
 L('03-puntatori', 'Puntatori',
   """Go passa le variabili **per copia**. Un **puntatore** (`*int`) contiene invece l'**indirizzo** di una variabile, così una funzione può modificarla:

```go
func Azzera(n *int) {
    *n = 0        // *n è "la variabile puntata"
}
x := 5
Azzera(&x)        // &x è "l'indirizzo di x"
// ora x vale 0
```""",
   'func Raddoppia(n *int) {\n    *n *= 2\n}\n\nv := 4\nRaddoppia(&v)\nfmt.Println(v)',
   'Scrivi `Scambia(a, b *int)` che scambia i valori delle due variabili.',
   prog('func Scambia(a, b *int) {\n    *a, *b = *b, *a\n}', 'x, y := 1, 2\nScambia(&x, &y)\nfmt.Println(x, y)'),
   'x, y := 1, 2\nScambia(&x, &y)\neq("x", x, 2)\neq("y", y, 1)',
   ['`*a, *b = *b, *a` scambia in una riga.', 'Si chiama con `Scambia(&x, &y)`.'], start=stub([('Scambia(a, b *int)', None)], 'x, y := 1, 2\nScambia(&x, &y)\nfmt.Println(x, y)')),
 L('04-ricevitore-puntatore', 'Metodi che modificano: ricevitore puntatore',
   """Un metodo con ricevitore normale lavora su una **copia**. Per modificare la struct serve un ricevitore **puntatore** `(e *Eroe)`; Go prende l'indirizzo da solo quando chiami `ada.Colpito(10)`.

```go
func (e *Eroe) Cura(n int) {
    e.Vita += n
}
```""",
   'type Contatore struct{ N int }\n\nfunc (c *Contatore) Incrementa() { c.N++ }',
   'Data la struct `Eroe`, scrivi `(e *Eroe) Colpito(danno int)` che toglie vita senza scendere sotto 0, e `(e Eroe) Vivo() bool`.',
   prog('type Eroe struct {\n    Nome string\n    Vita int\n}\n\nfunc (e *Eroe) Colpito(danno int) {\n    e.Vita -= danno\n    if e.Vita < 0 {\n        e.Vita = 0\n    }\n}\n\nfunc (e Eroe) Vivo() bool {\n    return e.Vita > 0\n}', 'ada := Eroe{"Ada", 100}\nada.Colpito(30)\nfmt.Println(ada.Vita)'),
   'ada := Eroe{Nome: "Ada", Vita: 100}\nada.Colpito(30)\neq("colpo", ada.Vita, 70)\ncheck("vivo", ada.Vivo())\nada.Colpito(500)\neq("minimo 0", ada.Vita, 0)\ncheck("sconfitto", !ada.Vivo())',
   ['`func (e *Eroe) Colpito(danno int) {`', 'Con un ricevitore normale la modifica andrebbe persa!'], start=prog('type Eroe struct {\n    Nome string\n    Vita int\n}\n\n// scrivi qui i metodi', 'fmt.Println(Eroe{"Ada", 100})')),
 L('05-costruttore', 'Costruttori: funzioni New',
   """Go non ha costruttori speciali: per convenzione si scrive una funzione `NewTipo` che prepara la struct e restituisce un **puntatore** (`&Tipo{...}`):

```go
func NewEroe(nome string) *Eroe {
    return &Eroe{Nome: nome, Vita: 100}
}
e := NewEroe("Ada")
e.Vita -= 5     // i campi si usano normalmente anche dal puntatore
```""",
   'type Moneta struct{ Valore int }\n\nfunc NewMoneta() *Moneta { return &Moneta{Valore: 1} }',
   'Data la struct `Conto`, scrivi `NewConto(titolare string) *Conto` (saldo 0) e il metodo `(c *Conto) Versa(importo int) int` che aggiunge e restituisce il saldo.',
   prog('type Conto struct {\n    Titolare string\n    Saldo    int\n}\n\nfunc NewConto(titolare string) *Conto {\n    return &Conto{Titolare: titolare}\n}\n\nfunc (c *Conto) Versa(importo int) int {\n    c.Saldo += importo\n    return c.Saldo\n}', 'c := NewConto("Ada")\nfmt.Println(c.Versa(50))'),
   'c := NewConto("Ada")\neq("titolare", c.Titolare, "Ada")\neq("saldo iniziale", c.Saldo, 0)\neq("versa", c.Versa(50), 50)\neq("versa ancora", c.Versa(20), 70)',
   ['`return &Conto{Titolare: titolare}`', 'Il ricevitore di `Versa` è un puntatore.'], start=prog('type Conto struct {\n    Titolare string\n    Saldo    int\n}\n\n// scrivi qui NewConto e Versa', 'fmt.Println(Conto{})')),
 L('06-embedding', 'Incorporare: embedding',
   """Go non ha l'ereditarietà, ma una struct può **incorporarne** un'altra scrivendo solo il tipo. I campi e i metodi incorporati si usano come se fossero propri:

```go
type Personaggio struct {
    Nome string
}
func (p Personaggio) Saluta() string { return "Ciao, sono " + p.Nome }

type Mago struct {
    Personaggio      // incorporato
    Mana int
}
m := Mago{Personaggio{"Merlo"}, 50}
m.Saluta()   // "Ciao, sono Merlo"
m.Nome       // "Merlo"
```""",
   'type Base struct{ ID int }\ntype Utente struct {\n    Base\n    Nome string\n}\n\nu := Utente{Base{7}, "Ada"}\nfmt.Println(u.ID)',
   'Data `Personaggio` (con il metodo `Saluta`), crea `Mago` che incorpora `Personaggio` e ha `Mana int`, con il metodo `(m *Mago) Incanta(costo int) bool`: se il mana basta lo toglie e restituisce `true`.',
   prog('type Personaggio struct {\n    Nome string\n}\n\nfunc (p Personaggio) Saluta() string {\n    return "Ciao, sono " + p.Nome\n}\n\ntype Mago struct {\n    Personaggio\n    Mana int\n}\n\nfunc (m *Mago) Incanta(costo int) bool {\n    if costo > m.Mana {\n        return false\n    }\n    m.Mana -= costo\n    return true\n}', 'fmt.Println(Personaggio{"Ada"}.Saluta())'),
   'm := Mago{Personaggio: Personaggio{Nome: "Merlo"}, Mana: 50}\neq("saluta ereditato", m.Saluta(), "Ciao, sono Merlo")\ncheck("incanta", m.Incanta(20))\neq("mana", m.Mana, 30)\ncheck("non basta", !m.Incanta(40))\neq("mana invariato", m.Mana, 30)',
   ['`type Mago struct { Personaggio; Mana int }` (su righe diverse).', 'Il ricevitore di `Incanta` è `*Mago`.'], start=prog('type Personaggio struct {\n    Nome string\n}\n\nfunc (p Personaggio) Saluta() string {\n    return "Ciao, sono " + p.Nome\n}\n\n// scrivi qui la struct Mago e il metodo Incanta', 'fmt.Println(Personaggio{"Ada"}.Saluta())')),
], B('Boss: l\'arena delle struct', 'Nell\'arena combattono struct.', [
   ('Crea la struct `Combattente` (`Nome string`, `Vita`, `Forza int`), `NewCombattente(nome string, vita, forza int) *Combattente` e i metodi `Vivo() bool` e `Subisci(d int)` (vita minima 0).', 'c := NewCombattente("A", 30, 10)\nc.Subisci(12)\neq("vita", c.Vita, 18)\nc.Subisci(100)\neq("minimo 0", c.Vita, 0)\ncheck("sconfitto", !c.Vivo())', ['Ricevitori puntatore per `Subisci`.', '`return &Combattente{nome, vita, forza}`']),
   ('Aggiungi `(c *Combattente) Colpisci(altro *Combattente)` che fa subire all\'altro la propria forza.', 'a := NewCombattente("A", 30, 10)\nb := NewCombattente("B", 15, 4)\na.Colpisci(b)\neq("colpo", b.Vita, 5)', ['`altro.Subisci(c.Forza)`', 'Entrambi sono puntatori.']),
   ('Scrivi `Duello(a, b *Combattente) string`: colpiscono a turno (prima `a`) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", Duello(NewCombattente("Ada", 20, 8), NewCombattente("Bob", 30, 5)), "Ada")\neq("duello 2", Duello(NewCombattente("Ada", 5, 1), NewCombattente("Bob", 30, 5)), "Bob")', ['`for a.Vivo() && b.Vivo() {`', 'Controlla `b.Vivo()` prima che risponda.']),
 ], prog('type Combattente struct {\n    Nome  string\n    Vita  int\n    Forza int\n}\n\nfunc NewCombattente(nome string, vita, forza int) *Combattente {\n    return &Combattente{Nome: nome, Vita: vita, Forza: forza}\n}\n\nfunc (c *Combattente) Vivo() bool {\n    return c.Vita > 0\n}\n\nfunc (c *Combattente) Subisci(d int) {\n    c.Vita -= d\n    if c.Vita < 0 {\n        c.Vita = 0\n    }\n}\n\nfunc (c *Combattente) Colpisci(altro *Combattente) {\n    altro.Subisci(c.Forza)\n}\n\nfunc Duello(a, b *Combattente) string {\n    for a.Vivo() && b.Vivo() {\n        a.Colpisci(b)\n        if b.Vivo() {\n            b.Colpisci(a)\n        }\n    }\n    if a.Vivo() {\n        return a.Nome\n    }\n    return b.Nome\n}', 'fmt.Println(Duello(NewCombattente("Ada", 20, 8), NewCombattente("Bob", 30, 5)))'),
   start=prog('// scrivi qui la struct Combattente e le sue funzioni', 'fmt.Println("arena")')))

# ------------------------------------------------------------ 9
sec('Interfacce ed errori', 'interfacce, Stringer, error, errori avvolti, type switch, defer', [
 L('01-interfacce', 'Interfacce',
   """Un'**interfaccia** elenca dei metodi. Ogni tipo che li ha la **soddisfa automaticamente**, senza dichiararlo:

```go
type Forma interface {
    Area() float64
}

type Quadrato struct{ Lato float64 }
func (q Quadrato) Area() float64 { return q.Lato * q.Lato }

var f Forma = Quadrato{2}   // va bene: Quadrato ha Area()
```""",
   'type Verso interface{ Verso() string }\ntype Gatto struct{}\n\nfunc (Gatto) Verso() string { return "miao" }',
   'Data l\'interfaccia `Forma`, crea `Cerchio` (`R float64`, area `3.14 * R * R`) e `Rett` (`B, H float64`) che la soddisfano, e scrivi `AreaTotale(forme []Forma) float64`.',
   prog('type Forma interface {\n    Area() float64\n}\n\ntype Cerchio struct {\n    R float64\n}\n\nfunc (c Cerchio) Area() float64 {\n    return 3.14 * c.R * c.R\n}\n\ntype Rett struct {\n    B, H float64\n}\n\nfunc (r Rett) Area() float64 {\n    return r.B * r.H\n}\n\nfunc AreaTotale(forme []Forma) float64 {\n    t := 0.0\n    for _, f := range forme {\n        t += f.Area()\n    }\n    return t\n}', 'fmt.Println(AreaTotale([]Forma{Rett{2, 3}}))'),
   'eq("cerchio", Cerchio{R: 1}.Area(), 3.14)\neq("totale", AreaTotale([]Forma{Cerchio{R: 10}, Rett{B: 2, H: 3}}), 320.0)\neq("vuoto", AreaTotale(nil), 0.0)',
   ['Ogni tipo ha il suo metodo `Area() float64`.', 'In `AreaTotale` chiami `f.Area()` senza sapere che forma è.'], start=prog('type Forma interface {\n    Area() float64\n}\n\n// scrivi qui Cerchio, Rett e AreaTotale', 'fmt.Println("forme")')),
 L('02-stringer', 'Descrivere un valore: String()',
   """`fmt` conosce l'interfaccia `fmt.Stringer`: se un tipo ha il metodo `String() string`, `Println` e `%v` lo usano per stamparlo.

```go
type Carta struct {
    Valore int
    Seme   string
}
func (c Carta) String() string {
    return fmt.Sprintf("%d di %s", c.Valore, c.Seme)
}
fmt.Println(Carta{7, "cuori"})   // 7 di cuori
```""",
   'type Oro int\n\nfunc (o Oro) String() string { return fmt.Sprintf("%d oro", int(o)) }',
   'Data la struct `Mostro`, aggiungi il metodo `String()` che restituisce ad esempio `Slime (lv 3)`.',
   prog('type Mostro struct {\n    Nome    string\n    Livello int\n}\n\nfunc (m Mostro) String() string {\n    return fmt.Sprintf("%s (lv %d)", m.Nome, m.Livello)\n}', 'fmt.Println(Mostro{"Slime", 3})'),
   'm := Mostro{Nome: "Slime", Livello: 3}\neq("String", m.String(), "Slime (lv 3)")\neq("con Sprint", pcfmt.Sprint(Mostro{Nome: "Topo", Livello: 1}), "Topo (lv 1)")',
   ['`func (m Mostro) String() string {`', '`fmt.Sprintf("%s (lv %d)", m.Nome, m.Livello)`'], start=prog('type Mostro struct {\n    Nome    string\n    Livello int\n}\n\n// scrivi qui il metodo String', 'fmt.Println(Mostro{"Slime", 3})')),
 L('03-errori', 'Gli errori sono valori',
   """In Go gli errori non si "lanciano": una funzione che può fallire restituisce un valore di tipo `error` come **ultimo** risultato, `nil` se è andato tutto bene.

```go
func Dividi(a, b int) (int, error) {
    if b == 0 {
        return 0, errors.New("divisione per zero")
    }
    return a / b, nil
}

if r, err := Dividi(1, 0); err != nil {
    fmt.Println("Errore:", err)
}
```""",
   'n, err := strconv.Atoi("12x")\nif err != nil {\n    fmt.Println("non è un numero")\n}\nfmt.Println(n)',
   'Scrivi `Preleva(saldo, importo int) (int, error)`: il nuovo saldo, oppure l\'errore `"saldo insufficiente"` se l\'importo supera il saldo, oppure `"importo non valido"` se è minore o uguale a 0.',
   prog('func Preleva(saldo, importo int) (int, error) {\n    if importo <= 0 {\n        return saldo, errors.New("importo non valido")\n    }\n    if importo > saldo {\n        return saldo, errors.New("saldo insufficiente")\n    }\n    return saldo - importo, nil\n}', 'fmt.Println(Preleva(100, 30))', ('errors', 'fmt')),
   's, err := Preleva(100, 30)\neq("prelievo", s, 70)\ncheck("nessun errore", err == nil)\n_, err = Preleva(10, 50)\ncheck("insufficiente", err != nil && err.Error() == "saldo insufficiente", "serve l\'errore saldo insufficiente")\n_, err = Preleva(10, 0)\ncheck("non valido", err != nil && err.Error() == "importo non valido", "serve l\'errore importo non valido")',
   ['`errors.New("saldo insufficiente")`', 'Se va tutto bene: `return saldo - importo, nil`.'], start=stub([('Preleva(saldo, importo int) (int, error)', '0, nil')], 'fmt.Println(Preleva(100, 30))', ('errors', 'fmt'))),
 L('04-wrap', 'Avvolgere e riconoscere errori',
   """- Un errore **sentinella** è una variabile da confrontare: `var ErrVuoto = errors.New("lista vuota")`
- `fmt.Errorf("contesto: %w", err)` **avvolge** un errore aggiungendo informazioni
- `errors.Is(err, ErrVuoto)` controlla se nella catena c'è quell'errore

```go
if err != nil {
    return fmt.Errorf("lettura del file: %w", err)
}
```""",
   'var ErrChiusa = errors.New("porta chiusa")\nerr := fmt.Errorf("entrata: %w", ErrChiusa)\nfmt.Println(err, errors.Is(err, ErrChiusa))',
   'Dichiara `ErrVuoto` (`"lista vuota"`), scrivi `Media(n []float64) (float64, error)` che lo restituisce con la lista vuota, e `MediaVoti(classe string, n []float64) (float64, error)` che chiama `Media` e, in caso di errore, lo **avvolge** come `"classe 3A: lista vuota"`.',
   prog('var ErrVuoto = errors.New("lista vuota")\n\nfunc Media(n []float64) (float64, error) {\n    if len(n) == 0 {\n        return 0, ErrVuoto\n    }\n    t := 0.0\n    for _, x := range n {\n        t += x\n    }\n    return t / float64(len(n)), nil\n}\n\nfunc MediaVoti(classe string, n []float64) (float64, error) {\n    m, err := Media(n)\n    if err != nil {\n        return 0, fmt.Errorf("classe %s: %w", classe, err)\n    }\n    return m, nil\n}', 'fmt.Println(MediaVoti("3A", nil))', ('errors', 'fmt')),
   'm, err := MediaVoti("1B", []float64{6, 8})\neq("media", m, 7.0)\ncheck("ok", err == nil)\n_, err = MediaVoti("3A", nil)\ncheck("messaggio", err != nil && err.Error() == "classe 3A: lista vuota", "atteso: classe 3A: lista vuota")\ncheck("avvolto", errors.Is(err, ErrVuoto), "usa %w per avvolgere ErrVuoto")',
   ['`var ErrVuoto = errors.New("lista vuota")`', '`fmt.Errorf("classe %s: %w", classe, err)`'], start=prog('// scrivi qui ErrVuoto, Media e MediaVoti', 'fmt.Println(errors.New("da fare"))', ('errors', 'fmt'))),
 L('05-type-switch', 'Che tipo è? type switch',
   """Una variabile di tipo `interface{}` (o `any`) può contenere **qualsiasi** valore. Un **type switch** scopre che tipo c'è dentro:

```go
func Descrivi(v any) string {
    switch x := v.(type) {
    case int:
        return fmt.Sprintf("intero %d", x)
    case string:
        return "testo " + x
    default:
        return "altro"
    }
}
```""",
   'var v any = 3.5\nif f, ok := v.(float64); ok {\n    fmt.Println("decimale", f)\n}',
   'Scrivi `Peso(v any) int`: per un `int` il valore stesso, per una `string` la sua lunghezza, per un `bool` 1 se vero e 0 se falso, per una `[]int` la somma, per tutto il resto -1.',
   prog('func Peso(v any) int {\n    switch x := v.(type) {\n    case int:\n        return x\n    case string:\n        return len(x)\n    case bool:\n        if x {\n            return 1\n        }\n        return 0\n    case []int:\n        t := 0\n        for _, n := range x {\n            t += n\n        }\n        return t\n    default:\n        return -1\n    }\n}', 'fmt.Println(Peso("ciao"))'),
   'eq("int", Peso(7), 7)\neq("string", Peso("ciao"), 4)\neq("bool", Peso(true), 1)\neq("falso", Peso(false), 0)\neq("slice", Peso([]int{1, 2, 3}), 6)\neq("altro", Peso(2.5), -1)',
   ['`switch x := v.(type) {`', 'In ogni `case`, `x` ha già il tipo giusto.'], start=stub([('Peso(v any) int', '0')], 'fmt.Println(Peso("ciao"))')),
 L('06-defer', 'Alla fine: defer, panic e recover',
   """`defer` rimanda una chiamata a quando la funzione **termina** (in ordine inverso se sono più di una). Si usa per "fare pulizia". Insieme a `recover`, può anche fermare un `panic` (un errore grave che altrimenti chiude il programma):

```go
func Sicura() (msg string) {
    defer func() {
        if r := recover(); r != nil {
            msg = fmt.Sprint("recuperato: ", r)
        }
    }()
    panic("boom")
}
```""",
   'defer fmt.Println("terzo")\ndefer fmt.Println("secondo")\nfmt.Println("primo")',
   'Scrivi `Prova(f func() int) (risultato int, ok bool)`: esegue `f`; se va tutto bene restituisce il risultato e `true`, se `f` va in **panic** restituisce 0 e `false` (usa `defer` e `recover`).',
   prog('func Prova(f func() int) (risultato int, ok bool) {\n    defer func() {\n        if recover() != nil {\n            risultato, ok = 0, false\n        }\n    }()\n    return f(), true\n}', 'fmt.Println(Prova(func() int { return 7 }))'),
   'r, ok := Prova(func() int { return 7 })\neq("valido", r, 7)\ncheck("ok", ok)\nr, ok = Prova(func() int { panic("boom") })\neq("panic", r, 0)\ncheck("non ok", !ok, "in caso di panic ok deve essere false")\nzero := 0\n_, ok = Prova(func() int { return 10 / zero })\ncheck("divisione per zero", !ok)',
   ['I ritorni con nome si possono cambiare dentro il `defer`.', '`defer func() { if recover() != nil { ... } }()`'], start=stub([('Prova(f func() int) (risultato int, ok bool)', '0, false')], 'fmt.Println(Prova(func() int { return 7 }))')),
], B('Boss: il Re dei Gopher', 'Il re mette alla prova interfacce ed errori.', [
   ('Crea l\'interfaccia `Incantesimo` con `Costo() int` e `Nome() string`, e i tipi `Fuoco` (costo 5) e `Gelo` (costo 3) che la soddisfano (struct vuote).', 'var i Incantesimo = Fuoco{}\neq("fuoco", i.Costo(), 5)\ni = Gelo{}\neq("gelo nome", i.Nome(), "gelo")', ['`type Fuoco struct{}` con `func (Fuoco) Costo() int { return 5 }`', 'Nomi: `"fuoco"` e `"gelo"`.']),
   ('Dichiara `ErrMana` (`"mana insufficiente"`) e scrivi `Lancia(mana int, inc Incantesimo) (int, error)`: il mana rimasto, oppure un errore che avvolge `ErrMana` come `"fuoco: mana insufficiente"`.', 'm, err := Lancia(10, Fuoco{})\neq("rimasto", m, 5)\ncheck("ok", err == nil)\n_, err = Lancia(2, Gelo{})\ncheck("errore", errors.Is(err, ErrMana), "avvolgi ErrMana con %w")\ncheck("messaggio", err != nil && err.Error() == "gelo: mana insufficiente")', ['`fmt.Errorf("%s: %w", inc.Nome(), ErrMana)`', 'Altrimenti `return mana - inc.Costo(), nil`.']),
   ('Scrivi `Sequenza(mana int, incs []Incantesimo) (lanciati int, err error)`: lancia in ordine finché il mana basta; al primo errore si ferma e lo restituisce.', 'n, err := Sequenza(12, []Incantesimo{Fuoco{}, Gelo{}, Fuoco{}})\neq("lanciati", n, 2)\ncheck("errore mana", errors.Is(err, ErrMana))\nn, err = Sequenza(20, []Incantesimo{Gelo{}})\neq("tutti", n, 1)\ncheck("nessun errore", err == nil)', ['`mana, err = Lancia(mana, inc)` nel ciclo.', 'Se `err != nil` fai `return`.']),
 ], prog('type Incantesimo interface {\n    Costo() int\n    Nome() string\n}\n\ntype Fuoco struct{}\n\nfunc (Fuoco) Costo() int    { return 5 }\nfunc (Fuoco) Nome() string { return "fuoco" }\n\ntype Gelo struct{}\n\nfunc (Gelo) Costo() int    { return 3 }\nfunc (Gelo) Nome() string { return "gelo" }\n\nvar ErrMana = errors.New("mana insufficiente")\n\nfunc Lancia(mana int, inc Incantesimo) (int, error) {\n    if inc.Costo() > mana {\n        return mana, fmt.Errorf("%s: %w", inc.Nome(), ErrMana)\n    }\n    return mana - inc.Costo(), nil\n}\n\nfunc Sequenza(mana int, incs []Incantesimo) (lanciati int, err error) {\n    for _, inc := range incs {\n        mana, err = Lancia(mana, inc)\n        if err != nil {\n            return\n        }\n        lanciati++\n    }\n    return\n}', 'fmt.Println(Lancia(10, Fuoco{}))', ('errors', 'fmt')),
   start=prog('// scrivi qui l\'interfaccia, i tipi e le funzioni', 'fmt.Println(errors.New("il re attende"))', ('errors', 'fmt'))))

# ------------------------------------------------------------ 10
sec('Concorrenza e generici', 'goroutine, WaitGroup, canali, select, Mutex, generici', [
 L('01-goroutine', 'Goroutine e WaitGroup',
   """`go f()` avvia `f` in una **goroutine**: un lavoro che procede in parallelo. Il programma però non aspetta: per attendere che finiscano si usa `sync.WaitGroup`.

```go
var wg sync.WaitGroup
for i := 0; i < 3; i++ {
    wg.Add(1)
    go func(n int) {
        defer wg.Done()
        fmt.Println("lavoro", n)
    }(i)
}
wg.Wait()   // aspetta tutte le goroutine
```""",
   'var wg sync.WaitGroup\nwg.Add(1)\ngo func() {\n    defer wg.Done()\n    fmt.Println("in parallelo")\n}()\nwg.Wait()',
   'Scrivi `Quadrati(n []int) []int`: calcola il quadrato di ogni numero **in una goroutine per elemento**, scrivendo ognuno nella sua posizione di una slice creata con `make`, e aspetta con un `WaitGroup`.',
   prog('func Quadrati(n []int) []int {\n    r := make([]int, len(n))\n    var wg sync.WaitGroup\n    for i, x := range n {\n        wg.Add(1)\n        go func(i, x int) {\n            defer wg.Done()\n            r[i] = x * x\n        }(i, x)\n    }\n    wg.Wait()\n    return r\n}', 'fmt.Println(Quadrati([]int{1, 2, 3}))', ('fmt', 'sync')),
   'eq("quadrati", Quadrati([]int{1, 2, 3, 4}), []int{1, 4, 9, 16})\neq("vuota", Quadrati([]int{}), []int{})',
   ['`r := make([]int, len(n))`: ogni goroutine scrive solo nella sua cella.', '`wg.Add(1)` prima di `go`, `defer wg.Done()` dentro.'], start=stub([('Quadrati(n []int) []int', 'nil')], 'fmt.Println(Quadrati([]int{1, 2, 3}))', ('fmt', 'sync'))),
 L('02-canali', 'Canali',
   """Un **canale** (`chan T`) permette alle goroutine di **passarsi valori**: `ch <- v` invia, `v := <-ch` riceve (e aspetta finché arriva qualcosa).

```go
ch := make(chan int)
go func() {
    ch <- 42
}()
fmt.Println(<-ch)   // 42
```""",
   'ch := make(chan string)\ngo func() { ch <- "ping" }()\nfmt.Println(<-ch)',
   'Scrivi `SommaParallela(a, b []int) int`: somma `a` in una goroutine e `b` in un\'altra, ognuna invia il suo risultato su un canale; ricevi i due valori e restituisci il totale.',
   prog('func somma(n []int, ch chan int) {\n    t := 0\n    for _, x := range n {\n        t += x\n    }\n    ch <- t\n}\n\nfunc SommaParallela(a, b []int) int {\n    ch := make(chan int)\n    go somma(a, ch)\n    go somma(b, ch)\n    return <-ch + <-ch\n}', 'fmt.Println(SommaParallela([]int{1, 2}, []int{3}))'),
   'eq("totale", SommaParallela([]int{1, 2, 3}, []int{10, 20}), 36)\neq("vuote", SommaParallela(nil, nil), 0)',
   ['Una funzione d\'aiuto `somma(n []int, ch chan int)` che finisce con `ch <- t`.', 'Ricevi due volte: `<-ch + <-ch`.'], start=stub([('SommaParallela(a, b []int) int', '-1')], 'fmt.Println(SommaParallela([]int{1, 2}, []int{3}))')),
 L('03-close-range', 'Chiudere e scorrere un canale',
   """Chi invia può **chiudere** il canale con `close(ch)` per dire "ho finito". `range` su un canale riceve valori finché non viene chiuso. Un canale **bufferizzato** (`make(chan int, 10)`) accetta valori senza aspettare finché non è pieno.

```go
ch := make(chan int, 3)
go func() {
    for i := 1; i <= 3; i++ {
        ch <- i
    }
    close(ch)
}()
for v := range ch {
    fmt.Println(v)
}
```""",
   'ch := make(chan string, 2)\nch <- "a"\nch <- "b"\nclose(ch)\nfor s := range ch {\n    fmt.Print(s)\n}\nfmt.Println()',
   'Scrivi `Generatore(n int) <-chan int` che restituisce un canale da cui si ricevono i numeri da 1 a n (inviati da una goroutine, che poi lo chiude), e `Raccogli(ch <-chan int) []int` che li raccoglie con `range`.',
   prog('func Generatore(n int) <-chan int {\n    ch := make(chan int)\n    go func() {\n        for i := 1; i <= n; i++ {\n            ch <- i\n        }\n        close(ch)\n    }()\n    return ch\n}\n\nfunc Raccogli(ch <-chan int) []int {\n    r := []int{}\n    for v := range ch {\n        r = append(r, v)\n    }\n    return r\n}', 'fmt.Println(Raccogli(Generatore(3)))'),
   'eq("da 1 a 4", Raccogli(Generatore(4)), []int{1, 2, 3, 4})\neq("zero", Raccogli(Generatore(0)), []int{})',
   ['La goroutine finisce con `close(ch)`, altrimenti `range` aspetta per sempre.', '`<-chan int` è un canale da cui si può solo ricevere.'], start=prog('// scrivi qui Generatore e Raccogli', 'fmt.Println("canali")')),
 L('04-select', 'Aspettare più canali: select',
   """`select` aspetta **il primo** tra più canali pronti. Con `time.After` si crea un **timeout**:

```go
select {
case v := <-risultati:
    fmt.Println("arrivato", v)
case <-time.After(100 * time.Millisecond):
    fmt.Println("troppo lento!")
}
```""",
   'veloce := make(chan string, 1)\nveloce <- "eccomi"\nselect {\ncase m := <-veloce:\n    fmt.Println(m)\ncase <-time.After(time.Second):\n    fmt.Println("timeout")\n}',
   'Scrivi `ConTimeout(lavoro func() int, ms int) (int, bool)`: esegue `lavoro` in una goroutine; se finisce entro `ms` millisecondi restituisce il risultato e `true`, altrimenti 0 e `false`.',
   prog('func ConTimeout(lavoro func() int, ms int) (int, bool) {\n    ch := make(chan int, 1)\n    go func() { ch <- lavoro() }()\n    select {\n    case v := <-ch:\n        return v, true\n    case <-time.After(time.Duration(ms) * time.Millisecond):\n        return 0, false\n    }\n}', 'fmt.Println(ConTimeout(func() int { return 7 }, 100))', ('fmt', 'time')),
   'v, ok := ConTimeout(func() int { return 7 }, 200)\neq("in tempo", v, 7)\ncheck("ok", ok, "il lavoro veloce deve riuscire")\n_, ok = ConTimeout(func() int { time.Sleep(300 * time.Millisecond); return 1 }, 20)\ncheck("scaduto", !ok, "il lavoro lento deve andare in timeout")',
   ['Un canale bufferizzato (`make(chan int, 1)`) evita che la goroutine resti bloccata.', '`time.Duration(ms) * time.Millisecond`'], start=stub([('ConTimeout(lavoro func() int, ms int) (int, bool)', '0, false')], 'fmt.Println(ConTimeout(func() int { return 7 }, 100))', ('fmt', 'time'))),
 L('05-mutex', 'Dati condivisi: Mutex',
   """Se più goroutine modificano la **stessa** variabile, i risultati si mescolano (*race condition*). Un `sync.Mutex` fa entrare una goroutine alla volta:

```go
var mu sync.Mutex
mu.Lock()
contatore++
mu.Unlock()
```""",
   'var mu sync.Mutex\nn := 0\nmu.Lock()\nn++\nmu.Unlock()\nfmt.Println(n)',
   'Scrivi `ContaParallelo(goroutine, giri int) int`: avvia `goroutine` goroutine che incrementano **lo stesso** contatore `giri` volte ciascuna, proteggendolo con un `Mutex`; restituisci il totale.',
   prog('func ContaParallelo(goroutine, giri int) int {\n    var mu sync.Mutex\n    var wg sync.WaitGroup\n    n := 0\n    for g := 0; g < goroutine; g++ {\n        wg.Add(1)\n        go func() {\n            defer wg.Done()\n            for i := 0; i < giri; i++ {\n                mu.Lock()\n                n++\n                mu.Unlock()\n            }\n        }()\n    }\n    wg.Wait()\n    return n\n}', 'fmt.Println(ContaParallelo(4, 100))', ('fmt', 'sync')),
   'eq("4 x 1000", ContaParallelo(4, 1000), 4000)\neq("nessuna", ContaParallelo(0, 5), 0)',
   ['Serve anche un `WaitGroup` per aspettare tutte le goroutine.', '`mu.Lock()` / `n++` / `mu.Unlock()`'], start=stub([('ContaParallelo(goroutine, giri int) int', '0')], 'fmt.Println(ContaParallelo(4, 100))', ('fmt', 'sync'))),
 L('06-generici', 'Funzioni generiche',
   """Con i **generici** una funzione lavora con tipi diversi. Il tipo è un parametro tra quadre, con un **vincolo** che dice cosa deve saper fare:

```go
type Numero interface {
    ~int | ~float64
}

func Somma[T Numero](s []T) T {
    var t T
    for _, x := range s {
        t += x
    }
    return t
}
Somma([]int{1, 2})        // 3
Somma([]float64{0.5, 1})  // 1.5
```

`comparable` è un vincolo già pronto: i tipi confrontabili con `==`.""",
   'func Primo[T any](s []T) T {\n    return s[0]\n}',
   'Scrivi `Contiene[T comparable](s []T, x T) bool` e `Filtra[T any](s []T, f func(T) bool) []T`.',
   prog('func Contiene[T comparable](s []T, x T) bool {\n    for _, v := range s {\n        if v == x {\n            return true\n        }\n    }\n    return false\n}\n\nfunc Filtra[T any](s []T, f func(T) bool) []T {\n    r := []T{}\n    for _, v := range s {\n        if f(v) {\n            r = append(r, v)\n        }\n    }\n    return r\n}', 'fmt.Println(Contiene([]string{"a"}, "a"))'),
   'eq("int", Contiene([]int{1, 2, 3}, 2), true)\neq("string", Contiene([]string{"re"}, "orco"), false)\neq("filtra", Filtra([]int{1, 2, 3, 4}, func(n int) bool { return n%2 == 0 }), []int{2, 4})\neq("filtra parole", Filtra([]string{"re", "drago"}, func(s string) bool { return len(s) > 2 }), []string{"drago"})',
   ['`func Contiene[T comparable](s []T, x T) bool {`', 'In `Filtra` parti da `r := []T{}`.'], start=prog('// scrivi qui Contiene e Filtra', 'fmt.Println("generici")')),
], B('Boss: la fabbrica di goroutine', 'L\'ultimo boss di Go è una catena di montaggio.', [
   ('Scrivi `Emetti(n ...int) <-chan int`: una goroutine invia i numeri su un canale e lo chiude.', 'r := []int{}\nfor v := range Emetti(1, 2, 3) {\n    r = append(r, v)\n}\neq("emessi", r, []int{1, 2, 3})', ['Crea il canale, avvia la goroutine, restituisci il canale.', 'Ricorda `close`.']),
   ('Scrivi `Trasforma(in <-chan int, f func(int) int) <-chan int`: una goroutine legge da `in`, applica `f` e invia su un nuovo canale, che chiude alla fine.', 'r := []int{}\nfor v := range Trasforma(Emetti(1, 2, 3), func(x int) int { return x * x }) {\n    r = append(r, v)\n}\neq("quadrati", r, []int{1, 4, 9})', ['`for v := range in { out <- f(v) }`', 'Poi `close(out)`.']),
   ('Scrivi `Riduci[T any](in <-chan T, iniziale T, f func(T, T) T) T`: combina tutti i valori ricevuti (generica).', 'eq("somma", Riduci(Trasforma(Emetti(1, 2, 3), func(x int) int { return x * 10 }), 0, func(a, b int) int { return a + b }), 60)', ['`acc := iniziale` e poi `acc = f(acc, v)` per ogni valore.', 'La firma: `func Riduci[T any](in <-chan T, iniziale T, f func(T, T) T) T`.']),
 ], prog('func Emetti(n ...int) <-chan int {\n    ch := make(chan int)\n    go func() {\n        for _, x := range n {\n            ch <- x\n        }\n        close(ch)\n    }()\n    return ch\n}\n\nfunc Trasforma(in <-chan int, f func(int) int) <-chan int {\n    out := make(chan int)\n    go func() {\n        for v := range in {\n            out <- f(v)\n        }\n        close(out)\n    }()\n    return out\n}\n\nfunc Riduci[T any](in <-chan T, iniziale T, f func(T, T) T) T {\n    acc := iniziale\n    for v := range in {\n        acc = f(acc, v)\n    }\n    return acc\n}', 'fmt.Println(Riduci(Emetti(1, 2, 3), 0, func(a, b int) int { return a + b }))'),
   start=prog('// scrivi qui Emetti, Trasforma e Riduci', 'fmt.Println("fabbrica")')))


# 4 spazi → tab, sia nel codice sia nei blocchi ``` delle spiegazioni.
def _tabs(code):
    return re.sub(r'^((?:    )+)', lambda m: '\t' * (len(m.group(1)) // 4), code, flags=re.M)


def _tabs_md(text):
    return re.sub(r'```go\n(.*?)```', lambda m: '```go\n' + _tabs(m.group(1)) + '```', text, flags=re.S)


COMMENT = _tabs(COMMENT)
for _s in S:
    for _l in _s['levels'] + [_s['boss']]:
        for _k in ('ex', 'sol', 'start', 'code', 'tests'):
            if _k in _l:
                _l[_k] = _tabs(_l[_k])
        _l['expl'] = _tabs_md(_l['expl'])
        for _p in _l.get('phases', []):
            _p['tests'] = _tabs(_p['tests'])
