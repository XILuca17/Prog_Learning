# Corso di Swift: un concetto per livello. Vedi scripts/course/build.py
# Nota: i test vengono aggiunti in fondo al file dell'utente (codice top-level).
FENCE = 'swift'
S = []


def stub(sigs):
    return '\n\n'.join(f'func {s} {{\n    // scrivi qui\n' + (f'    return {z}\n' if z else '') + '}' for s, z in sigs) + '\n'


COMMENT = '// scrivi qui'
SCRIVI = '// scrivi qui le funzioni\n'


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def O(id, title, expl, ex, task, sol, out, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=None, out=out, hints=hints, **kw)


def P(id, title, expl, ex, code, hints):
    return dict(id=id, title=title, type='predict', expl=expl, ex=ex, code=code, hints=hints)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol, start):
    return dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol, start=start)


# ------------------------------------------------------------ 1
sec('Primi passi', 'print, let e var, tipi e conversioni, interpolazione, costanti', [
 O('01-print', 'Il primo programma',
   """In Swift il codice si scrive direttamente, riga dopo riga. Per stampare si usa `print`:

```swift
print("Ciao!")
print(3 * 7)
```

Niente `;` alla fine delle righe!""",
   'print("Benvenuto in PixelCode")',
   'Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice con l\'interpolazione `\\(...)`).',
   'print("Ciao, mondo!")\nprint("Il risultato è \\(3 * 7)")',
   'Ciao, mondo!\nIl risultato è 21',
   ['`\\(3 * 7)` dentro le virgolette inserisce il risultato.', '`print("Il risultato è \\(3 * 7)")`']),
 O('02-let-var', 'let e var',
   """- `let` crea una **costante**: non può cambiare (preferiscila sempre)
- `var` crea una variabile che può cambiare

Swift deduce il tipo da solo, ma puoi anche scriverlo:

```swift
let nome = "Ada"
var vite: Int = 3
vite -= 1
```""",
   'var oro = 50\noro += 10\nprint("Oro: \\(oro)")',
   'Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.',
   'var monete = 20\nmonete += 15\nmonete *= 2\nprint("Monete: \\(monete)")',
   'Monete: 70',
   ['Serve `var`, perché cambia.', '`monete += 15` e `monete *= 2`.']),
 L('03-divisione', 'Divisione e conversioni',
   """Tra due `Int`, `/` è una divisione **intera** e `%` dà il resto. Swift **non** mescola i tipi da solo: per i decimali converti con `Double(...)`.

Per farlo controllare dal gioco, scriverai delle **funzioni**:

```swift
func media(_ a: Int, _ b: Int) -> Double {
    return Double(a + b) / 2
}
```

Il `_` permette di chiamarla senza scrivere i nomi: `media(3, 4)`.""",
   'print(17 / 5)          // 3\nprint(17 % 5)          // 2\nprint(Double(17) / 5)  // 3.4',
   'Completa `minutiAvanzati(_ totale: Int)` (i minuti che restano tolte le ore piene) e `media(_ a: Int, _ b: Int)` (con la virgola).',
   'func minutiAvanzati(_ totale: Int) -> Int {\n    return totale % 60\n}\n\nfunc media(_ a: Int, _ b: Int) -> Double {\n    return Double(a + b) / 2\n}\n',
   'eq("135 minuti", minutiAvanzati(135), 15)\neq("60 minuti", minutiAvanzati(60), 0)\neq("media 3 e 4", media(3, 4), 3.5)',
   ['`totale % 60`', '`Double(a + b) / 2`'], start=stub([('minutiAvanzati(_ totale: Int) -> Int', '-1'), ('media(_ a: Int, _ b: Int) -> Double', '0')])),
 L('04-interpolazione', 'Testo: interpolazione',
   """Dentro una stringa, `\\(...)` inserisce un valore. Le stringhe si uniscono con `+`:

```swift
let nome = "Ada"
let lv = 7
"\\(nome) lv\\(lv)"        // "Ada lv7"
"\\(nome.count) lettere"   // count è il numero di caratteri
```""",
   'let nome = "Luna"\nprint("\\(nome) ha \\(nome.count) lettere")',
   'Completa `scheda(_ nome: String, _ livello: Int, _ oro: Int)` → ad esempio `"Luna lv4 - 12 oro"`.',
   'func scheda(_ nome: String, _ livello: Int, _ oro: Int) -> String {\n    return "\\(nome) lv\\(livello) - \\(oro) oro"\n}\n',
   'eq("Luna", scheda("Luna", 4, 12), "Luna lv4 - 12 oro")\neq("Bob", scheda("Bob", 10, 0), "Bob lv10 - 0 oro")',
   ['`"\\(nome) lv\\(livello) - \\(oro) oro"`', 'Attenzione agli spazi.'], start=stub([('scheda(_ nome: String, _ livello: Int, _ oro: Int) -> String', '""')])),
 L('05-costanti', 'Costanti globali',
   """Le costanti fisse del programma si dichiarano con `let` fuori dalle funzioni, e le funzioni possono usarle:

```swift
let vitaMassima = 100

func cura(_ vita: Int) -> Int {
    return min(vita + 20, vitaMassima)
}
```""",
   'let piGreco = 3.14159\nprint(2 * piGreco)',
   'Dichiara `let secondiOra = 3600` e completa `secondi(_ ore: Int, _ minuti: Int)` usandola.',
   'let secondiOra = 3600\n\nfunc secondi(_ ore: Int, _ minuti: Int) -> Int {\n    return ore * secondiOra + minuti * 60\n}\n',
   'eq("costante", secondiOra, 3600)\neq("1h30", secondi(1, 30), 5400)\neq("0h1", secondi(0, 1), 60)',
   ['`let secondiOra = 3600` fuori dalla funzione.', 'Un minuto sono 60 secondi.'], start=stub([('secondi(_ ore: Int, _ minuti: Int) -> Int', '0')])),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera; `print(x, terminator: "")` non va a capo; un `Double` si stampa sempre con il punto (`3.0`).',
   'print("a", terminator: "")\nprint("b")',
   'let x = 7\nlet y = 2\nprint(x / y)\nprint(x % y)\nprint(Double(x) / Double(y))\nprint("\\(x) + \\(y) = \\(x + y)")\nprint(x > y)\nprint(Double(y))\nprint("A", terminator: "")\nprint("B")',
   ['`Double(7) / Double(2)` fa 3.5.', '`Double(2)` si stampa `2.0`.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Scrivi `totale(_ prezzo: Int, _ quantita: Int) -> Int`.', 'eq("totale", totale(12, 5), 60)', ['`return prezzo * quantita`', 'Ricorda i `_` davanti ai parametri.']),
   ('Aggiungi `scontato(_ prezzo: Int, _ sconto: Int) -> Double` (sconto in percentuale).', 'eq("20%", scontato(50, 20), 40.0)\neq("15%", scontato(10, 15), 8.5)', ['`Double(prezzo * (100 - sconto)) / 100`', 'Converti prima di dividere.']),
   ('Aggiungi `scontrino(_ quantita: Int, _ prezzo: Int) -> String` → `"5 pozioni x 12 = 60"`.', 'eq("scontrino", scontrino(5, 12), "5 pozioni x 12 = 60")', ['Usa l\'interpolazione.', 'Riusa `totale`.']),
 ], 'func totale(_ prezzo: Int, _ quantita: Int) -> Int {\n    return prezzo * quantita\n}\n\nfunc scontato(_ prezzo: Int, _ sconto: Int) -> Double {\n    return Double(prezzo * (100 - sconto)) / 100\n}\n\nfunc scontrino(_ quantita: Int, _ prezzo: Int) -> String {\n    return "\\(quantita) pozioni x \\(prezzo) = \\(totale(prezzo, quantita))"\n}\n', SCRIVI))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'Bool, if, else if, && || !, ternario, switch', [
 L('01-bool', 'Vero o falso: Bool',
   """I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `Bool`: `true` o `false`.

```swift
let vite = 0
let sconfitto = vite == 0   // true
```""",
   'print(5 > 3)',
   'Completa `sconfitto(_ vite: Int)`: vero se le vite sono 0 o meno.',
   'func sconfitto(_ vite: Int) -> Bool {\n    return vite <= 0\n}\n',
   'eq("0 vite", sconfitto(0), true)\neq("3 vite", sconfitto(3), false)\neq("-1", sconfitto(-1), true)',
   ['`return vite <= 0`', 'Il confronto è già un `Bool`.'], start=stub([('sconfitto(_ vite: Int) -> Bool', 'false')])),
 L('02-if', 'Se... altrimenti: if ed else',
   """In Swift le parentesi attorno alla condizione non servono, ma le graffe sì:

```swift
if punti >= 100 {
    print("Superato!")
} else {
    print("Riprova")
}
```""",
   'let eta = 15\nif eta >= 18 {\n    print("maggiorenne")\n} else {\n    print("minorenne")\n}',
   'Completa `segno(_ n: Int)`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.',
   'func segno(_ n: Int) -> String {\n    if n > 0 {\n        return "positivo"\n    } else {\n        return "non positivo"\n    }\n}\n',
   'eq("5", segno(5), "positivo")\neq("-2", segno(-2), "non positivo")\neq("0", segno(0), "non positivo")',
   ['La condizione è `n > 0`.', 'Un `return` per ramo.'], start=stub([('segno(_ n: Int) -> String', '""')])),
 L('03-else-if', 'Più casi: else if',
   """```swift
if voto >= 9 {
    return "ottimo"
} else if voto >= 6 {
    return "sufficiente"
}
return "insufficiente"
```""",
   'let t = 18\nif t > 25 {\n    print("caldo")\n} else if t > 15 {\n    print("mite")\n} else {\n    print("freddo")\n}',
   'Completa `rango(_ punti: Int)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   'func rango(_ punti: Int) -> String {\n    if punti >= 90 {\n        return "oro"\n    } else if punti >= 70 {\n        return "argento"\n    } else if punti >= 50 {\n        return "bronzo"\n    }\n    return "nessuno"\n}\n',
   'eq("95", rango(95), "oro")\neq("70", rango(70), "argento")\neq("55", rango(55), "bronzo")\neq("10", rango(10), "nessuno")',
   ['Parti dalla soglia più alta.', 'L\'ultimo `return` copre il resto.'], start=stub([('rango(_ punti: Int) -> String', '""')])),
 L('04-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non):

```swift
if eta >= 12 && biglietto { ... }
if !piove { ... }
```""",
   'let pioggia = false\nprint(!pioggia)',
   'Completa `puoEntrare(_ eta: Int, _ biglietto: Bool)`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   'func puoEntrare(_ eta: Int, _ biglietto: Bool) -> Bool {\n    return (eta >= 12 && biglietto) || eta >= 65\n}\n',
   'eq("ragazzo con biglietto", puoEntrare(14, true), true)\neq("ragazzo senza", puoEntrare(14, false), false)\neq("bambino", puoEntrare(8, true), false)\neq("anziano", puoEntrare(70, false), true)',
   ['Due casi uniti da `||`.', 'Restituisci direttamente l\'espressione.'], start=stub([('puoEntrare(_ eta: Int, _ biglietto: Bool) -> Bool', 'false')])),
 L('05-ternario', 'L\'operatore ternario',
   """`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`:

```swift
let m = a > b ? a : b
let s = n % 2 == 0 ? "pari" : "dispari"
```""",
   'let n = 7\nprint(n % 2 == 0 ? "pari" : "dispari")',
   'Completa `massimo3(_ a: Int, _ b: Int, _ c: Int)` con l\'operatore ternario (senza `max`).',
   'func massimo3(_ a: Int, _ b: Int, _ c: Int) -> Int {\n    let m = a > b ? a : b\n    return m > c ? m : c\n}\n',
   'eq("in mezzo", massimo3(3, 9, 4), 9)\neq("ultimo", massimo3(1, 2, 3), 3)\neq("primo", massimo3(5, 5, -1), 5)',
   ['Prima il massimo tra `a` e `b`.', 'Poi confrontalo con `c`.'], start=stub([('massimo3(_ a: Int, _ b: Int, _ c: Int) -> Int', '0')])),
 L('06-switch', 'Scegliere tra tanti: switch',
   """Lo `switch` di Swift deve coprire **tutti** i casi (`default` per il resto), non serve `break` e accetta anche intervalli:

```swift
switch voto {
case 9, 10:
    return "ottimo"
case 6..<9:
    return "buono"
default:
    return "da rifare"
}
```""",
   'let ora = 14\nswitch ora {\ncase 6...11:\n    print("mattina")\ncase 12...17:\n    print("pomeriggio")\ndefault:\n    print("sera")\n}',
   'Completa `valore(_ rarita: String)` con uno `switch`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.',
   'func valore(_ rarita: String) -> Int {\n    switch rarita {\n    case "comune":\n        return 1\n    case "raro":\n        return 5\n    case "epico", "leggendario":\n        return 20\n    default:\n        return 0\n    }\n}\n',
   'eq("comune", valore("comune"), 1)\neq("raro", valore("raro"), 5)\neq("leggendario", valore("leggendario"), 20)\neq("altro", valore("boh"), 0)',
   ['`switch rarita { case "comune": return 1 ... }`', 'Più valori nello stesso `case`, separati da virgola.'], start=stub([('valore(_ rarita: String) -> Int', '-1')])),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `pedaggio(_ eta: Int) -> Int` con uno `switch` e gli intervalli: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq("bambino", pedaggio(6), 0)\neq("adulto", pedaggio(30), 5)\neq("10 anni", pedaggio(10), 5)\neq("anziano", pedaggio(70), 2)', ['`case 0..<10: return 0`', '`case 65...: return 2`']),
   ('Aggiungi `puoPassare(_ eta: Int, _ monete: Int) -> Bool`.', 'eq("bastano", puoPassare(30, 5), true)\neq("non bastano", puoPassare(30, 4), false)', ['`monete >= pedaggio(eta)`', 'Riusa `pedaggio`.']),
   ('Aggiungi `messaggio(_ eta: Int, _ monete: Int) -> String`: `"Passa pure"` oppure `"Ti mancano N monete"`.', 'eq("passa", messaggio(30, 9), "Passa pure")\neq("mancano", messaggio(30, 2), "Ti mancano 3 monete")', ['Un ternario con `puoPassare`.', '`"Ti mancano \\(pedaggio(eta) - monete) monete"`']),
 ], 'func pedaggio(_ eta: Int) -> Int {\n    switch eta {\n    case ..<10:\n        return 0\n    case 65...:\n        return 2\n    default:\n        return 5\n    }\n}\n\nfunc puoPassare(_ eta: Int, _ monete: Int) -> Bool {\n    return monete >= pedaggio(eta)\n}\n\nfunc messaggio(_ eta: Int, _ monete: Int) -> String {\n    return puoPassare(eta, monete) ? "Passa pure" : "Ti mancano \\(pedaggio(eta) - monete) monete"\n}\n', SCRIVI))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for-in e intervalli, stride, while, repeat-while, break e continue, annidati', [
 O('01-for', 'Il ciclo for-in',
   """`for` scorre un **intervallo**: `1...5` va da 1 a 5 inclusi, `0..<5` da 0 a 4.

```swift
for i in 1...3 {
    print("giro \\(i)")
}
```""",
   'for i in 1...3 {\n    print(i * 10)\n}',
   'Stampa i numeri da 1 a 5, uno per riga.',
   'for i in 1...5 {\n    print(i)\n}',
   '1\n2\n3\n4\n5',
   ['`for i in 1...5`', '`print(i)`']),
 L('02-stride', 'Passi: stride',
   """Per contare a passi diversi da 1 c'è `stride`:

```swift
for i in stride(from: 0, through: 10, by: 2) { }   // 0, 2, ... 10
for i in stride(from: 5, to: 0, by: -1) { }        // 5, 4, 3, 2, 1
```

Un **accumulatore** raccoglie il risultato giro dopo giro.""",
   'var somma = 0\nfor i in 1...10 {\n    somma += i\n}\nprint(somma)',
   'Completa `sommaPari(_ n: Int)`: la somma dei pari da 2 a n, usando `stride`.',
   'func sommaPari(_ n: Int) -> Int {\n    var totale = 0\n    for i in stride(from: 2, through: n, by: 2) {\n        totale += i\n    }\n    return totale\n}\n',
   'eq("fino a 10", sommaPari(10), 30)\neq("fino a 7", sommaPari(7), 12)\neq("fino a 1", sommaPari(1), 0)',
   ['`stride(from: 2, through: n, by: 2)`', 'Parti da `var totale = 0`.'], start=stub([('sommaPari(_ n: Int) -> Int', '-1')])),
 L('03-while', 'Finché è vero: while',
   """```swift
var n = 1
while n < 100 {
    n *= 2
}
```""",
   'var vite = 3\nwhile vite > 0 {\n    print(vite)\n    vite -= 1\n}',
   'Completa `anniPerRaddoppio(_ iniziali: Double)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?',
   'func anniPerRaddoppio(_ iniziali: Double) -> Int {\n    var soldi = iniziali\n    var anni = 0\n    while soldi < iniziali * 2 {\n        soldi *= 1.1\n        anni += 1\n    }\n    return anni\n}\n',
   'eq("da 100", anniPerRaddoppio(100), 8)\neq("da 1", anniPerRaddoppio(1), 8)',
   ['I parametri non si modificano: copia in un `var soldi`.', 'In Swift non c\'è `++`: usa `anni += 1`.'], start=stub([('anniPerRaddoppio(_ iniziali: Double) -> Int', '0')])),
 L('04-repeat-while', 'Almeno una volta: repeat-while',
   """`repeat { ... } while condizione` esegue il blocco **almeno una volta**:

```swift
var n = 0
repeat {
    n += 1
} while n < 3
```""",
   'let x = 10\nrepeat {\n    print("eseguito")\n} while x < 5',
   'Completa `sommaCifre(_ numero: Int)` con un `repeat-while` (per 0 dà 0).',
   'func sommaCifre(_ numero: Int) -> Int {\n    var n = numero\n    var s = 0\n    repeat {\n        s += n % 10\n        n /= 10\n    } while n > 0\n    return s\n}\n',
   'eq("2024", sommaCifre(2024), 8)\neq("999", sommaCifre(999), 27)\neq("0", sommaCifre(0), 0)',
   ['Copia il parametro in un `var n`.', '`s += n % 10` poi `n /= 10`.'], start=stub([('sommaCifre(_ numero: Int) -> Int', '-1')])),
 L('05-break-continue', 'break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro dopo""",
   'for i in 1...10 {\n    if i % 2 == 0 { continue }\n    if i > 7 { break }\n    print(i)\n}',
   'Completa `primoDivisore(_ n: Int)`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.',
   'func primoDivisore(_ n: Int) -> Int {\n    var d = 2\n    while d < n {\n        if n % d == 0 {\n            break\n        }\n        d += 1\n    }\n    return d\n}\n',
   'eq("91", primoDivisore(91), 7)\neq("primo", primoDivisore(13), 13)\neq("pari", primoDivisore(100), 2)',
   ['Un `var d = 2` e un ciclo `while d < n`.', 'Appena `n % d == 0`, `break`.'], start=stub([('primoDivisore(_ n: Int) -> Int', '0')])),
 O('06-annidati', 'Cicli annidati',
   """```swift
for r in 1...2 {
    for c in 1...3 {
        print(r * c, terminator: " ")
    }
    print()
}
```""",
   'for i in 1...3 {\n    print(String(repeating: "*", count: i))\n}',
   'Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati** (senza `String(repeating:)`).',
   'for r in stride(from: 4, through: 1, by: -1) {\n    for _ in 1...r {\n        print("*", terminator: "")\n    }\n    print()\n}',
   '****\n***\n**\n*',
   ['Il ciclo esterno: `stride(from: 4, through: 1, by: -1)`.', 'Quello interno stampa `*` con `terminator: ""`.']),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `fattoriale(_ n: Int) -> Int`.', 'eq("5!", fattoriale(5), 120)\neq("0!", fattoriale(0), 1)\neq("15!", fattoriale(15), 1307674368000)', ['Accumulatore `var r = 1`.', 'Attento: `2...n` con n minore di 2 dà errore; usa `stride` o un `while`.']),
   ('Aggiungi `scale(_ piani: Int) -> Int`: quante scale se ognuna sale 3 piani (con `while`).', 'eq("10 piani", scale(10), 4)\neq("9 piani", scale(9), 3)\neq("0", scale(0), 0)', ['Due contatori.', '`while saliti < piani`']),
   ('Aggiungi `primo(_ n: Int) -> Bool`.', 'eq("2", primo(2), true)\neq("97", primo(97), true)\neq("91", primo(91), false)\neq("1", primo(1), false)', ['Minori di 2: falso.', 'Prova i divisori finché `d * d <= n`.']),
 ], 'func fattoriale(_ n: Int) -> Int {\n    var r = 1\n    for i in stride(from: 2, through: n, by: 1) {\n        r *= i\n    }\n    return r\n}\n\nfunc scale(_ piani: Int) -> Int {\n    var saliti = 0\n    var n = 0\n    while saliti < piani {\n        saliti += 3\n        n += 1\n    }\n    return n\n}\n\nfunc primo(_ n: Int) -> Bool {\n    if n < 2 {\n        return false\n    }\n    var d = 2\n    while d * d <= n {\n        if n % d == 0 {\n            return false\n        }\n        d += 1\n    }\n    return true\n}\n', SCRIVI))

# ------------------------------------------------------------ 4
sec('Funzioni', 'etichette dei parametri, valori predefiniti, variadici, tuple, inout, ricorsione', [
 L('01-etichette', 'Etichette dei parametri',
   """In Swift i parametri hanno un'**etichetta** che si scrive anche quando chiami la funzione. Si può dare un'etichetta esterna diversa, oppure toglierla con `_`:

```swift
func saluta(nome: String) -> String { "Ciao, \\(nome)!" }
saluta(nome: "Ada")

func sposta(da a: Int, verso b: Int) -> Int { b - a }
sposta(da: 3, verso: 10)    // 7
```""",
   'func area(base: Int, altezza: Int) -> Int {\n    return base * altezza\n}\nprint(area(base: 3, altezza: 4))',
   'Scrivi `perimetro(base: Int, altezza: Int) -> Int` (con le etichette) e `distanza(da a: Int, a b: Int) -> Int` (la differenza in valore assoluto, `abs`).',
   'func perimetro(base: Int, altezza: Int) -> Int {\n    return 2 * (base + altezza)\n}\n\nfunc distanza(da x: Int, a y: Int) -> Int {\n    return abs(y - x)\n}\n',
   'eq("3x4", perimetro(base: 3, altezza: 4), 14)\neq("distanza", distanza(da: 10, a: 3), 7)',
   ['Le etichette si scrivono anche nella chiamata.', 'Nella firma: etichetta esterna, poi nome interno: `da x: Int`.'], start=SCRIVI),
 L('02-predefiniti', 'Valori predefiniti',
   """Un parametro può avere un **valore predefinito**: chi chiama può ometterlo.

```swift
func saluta(_ nome: String, saluto: String = "Ciao") -> String {
    return "\\(saluto), \\(nome)!"
}
saluta("Ada")                    // "Ciao, Ada!"
saluta("Ada", saluto: "Salve")   // "Salve, Ada!"
```""",
   'func potenza(_ b: Int, esponente e: Int = 2) -> Int {\n    var r = 1\n    for _ in 0..<e { r *= b }\n    return r\n}',
   'Scrivi `barra(_ pieni: Int, totale: Int = 10, simbolo: String = "#") -> String`: `pieni` simboli seguiti da trattini fino a `totale`.',
   'func barra(_ pieni: Int, totale: Int = 10, simbolo: String = "#") -> String {\n    return String(repeating: simbolo, count: pieni) + String(repeating: "-", count: totale - pieni)\n}\n',
   'eq("predefiniti", barra(3), "###-------")\neq("totale", barra(3, totale: 5), "###--")\neq("simbolo", barra(2, totale: 4, simbolo: "*"), "**--")',
   ['`String(repeating: simbolo, count: pieni)`', 'I predefiniti: `totale: Int = 10`.'], start=SCRIVI),
 L('03-variadici', 'Quanti argomenti vuoi',
   """Con `...` dopo il tipo, una funzione accetta **quanti argomenti vuoi**; dentro, sono un array:

```swift
func somma(_ numeri: Int...) -> Int {
    var t = 0
    for n in numeri { t += n }
    return t
}
somma(1, 2, 3)   // 6
somma()          // 0
```""",
   'func saluta(_ nomi: String...) {\n    for n in nomi { print("Ciao \\(n)") }\n}',
   'Scrivi `massimo(_ primo: Int, _ altri: Int...) -> Int` con un ciclo.',
   'func massimo(_ primo: Int, _ altri: Int...) -> Int {\n    var m = primo\n    for n in altri {\n        if n > m {\n            m = n\n        }\n    }\n    return m\n}\n',
   'eq("tre numeri", massimo(3, 9, 2), 9)\neq("uno solo", massimo(-4), -4)',
   ['Parti da `var m = primo`.', 'Scorri `altri` con un `for`.'], start=SCRIVI),
 L('04-tuple', 'Più risultati: tuple',
   """Una funzione può restituire **più valori** insieme in una **tupla**, anche con i nomi:

```swift
func dividi(_ a: Int, _ b: Int) -> (quoziente: Int, resto: Int) {
    return (a / b, a % b)
}
let r = dividi(17, 5)
r.quoziente    // 3
let (q, resto) = dividi(17, 5)   // si possono separare
```""",
   'let punto = (x: 3, y: 4)\nprint(punto.x + punto.y)',
   'Scrivi `minMax(_ v: [Int]) -> (min: Int, max: Int)` con un ciclo.',
   'func minMax(_ v: [Int]) -> (min: Int, max: Int) {\n    var lo = v[0]\n    var hi = v[0]\n    for x in v {\n        if x < lo { lo = x }\n        if x > hi { hi = x }\n    }\n    return (lo, hi)\n}\n',
   'let mm = minMax([4, -2, 9, 3])\neq("min", mm.min, -2)\neq("max", mm.max, 9)\nlet (a, b) = minMax([7])\neq("uno solo", a + b, 14)',
   ['Parti dal primo elemento per entrambi.', '`return (lo, hi)`'], start=stub([('minMax(_ v: [Int]) -> (min: Int, max: Int)', '(0, 0)')])),
 L('05-inout', 'Modificare un argomento: inout',
   """I parametri sono costanti. Con `inout` la funzione può **modificare** la variabile di chi la chiama, che va passata con `&`:

```swift
func raddoppia(_ n: inout Int) {
    n *= 2
}
var oro = 5
raddoppia(&oro)    // oro ora vale 10
```""",
   'func azzera(_ x: inout Int) { x = 0 }\nvar v = 9\nazzera(&v)\nprint(v)',
   'Scrivi `scambia(_ a: inout Int, _ b: inout Int)` e `colpisci(_ vita: inout Int, danno: Int)` (vita minima 0).',
   'func scambia(_ a: inout Int, _ b: inout Int) {\n    let t = a\n    a = b\n    b = t\n}\n\nfunc colpisci(_ vita: inout Int, danno: Int) {\n    vita = max(vita - danno, 0)\n}\n',
   'var x = 1\nvar y = 2\nscambia(&x, &y)\neq("scambio", [x, y], [2, 1])\nvar pv = 10\ncolpisci(&pv, danno: 4)\neq("colpo", pv, 6)\ncolpisci(&pv, danno: 50)\neq("minimo 0", pv, 0)',
   ['Serve una variabile d\'appoggio.', '`vita = max(vita - danno, 0)`'], start=SCRIVI),
 L('06-ricorsione', 'Ricorsione',
   """Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un caso base:

```swift
func fattoriale(_ n: Int) -> Int {
    if n <= 1 { return 1 }
    return n * fattoriale(n - 1)
}
```""",
   'func somma(_ n: Int) -> Int {\n    return n == 0 ? 0 : n + somma(n - 1)\n}',
   'Scrivi in modo ricorsivo `potenza(_ b: Int, _ e: Int) -> Int` e `fib(_ n: Int) -> Int`.',
   'func potenza(_ b: Int, _ e: Int) -> Int {\n    if e == 0 { return 1 }\n    return b * potenza(b, e - 1)\n}\n\nfunc fib(_ n: Int) -> Int {\n    if n < 2 { return n }\n    return fib(n - 1) + fib(n - 2)\n}\n',
   'eq("2^10", potenza(2, 10), 1024)\neq("3^0", potenza(3, 0), 1)\neq("fib 10", fib(10), 55)\neq("fib 0", fib(0), 0)',
   ['`potenza`: caso base `e == 0`.', '`fib`: casi base `n < 2`.'], start=stub([('potenza(_ b: Int, _ e: Int) -> Int', '0'), ('fib(_ n: Int) -> Int', '-1')])),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni.', [
   ('Scrivi `converti(_ gradi: Double, verso: String = "F") -> Double`: `"F"` da Celsius a Fahrenheit, `"C"` il contrario.', 'eq("37", converti(37), 98.6)\neq("212 F", converti(212, verso: "C"), 100.0)', ['Un valore predefinito.', 'Il contrario: `(gradi - 32) * 5 / 9`.']),
   ('Aggiungi `media(_ valori: Double...) -> Double` (0 se nessuno).', 'eq("tre", media(1, 2, 6), 3.0)\neq("nessuno", media(), 0.0)', ['`valori.isEmpty`', 'Dividi per `Double(valori.count)`.']),
   ('Aggiungi `mcd(_ a: Int, _ b: Int) -> Int` ricorsivo (Euclide).', 'eq("12 e 18", mcd(12, 18), 6)\neq("17 e 5", mcd(17, 5), 1)\neq("con 0", mcd(7, 0), 7)', ['Caso base `b == 0`.', '`return mcd(b, a % b)`']),
 ], 'func converti(_ gradi: Double, verso: String = "F") -> Double {\n    return verso == "F" ? gradi * 9 / 5 + 32 : (gradi - 32) * 5 / 9\n}\n\nfunc media(_ valori: Double...) -> Double {\n    if valori.isEmpty { return 0 }\n    var s = 0.0\n    for v in valori { s += v }\n    return s / Double(valori.count)\n}\n\nfunc mcd(_ a: Int, _ b: Int) -> Int {\n    if b == 0 { return a }\n    return mcd(b, a % b)\n}\n', SCRIVI))

# ------------------------------------------------------------ 5
sec('Stringhe', 'count, prefix e suffix, confronti, contains e replacing, Character, split e joined, Int(String)', [
 L('01-prefix', 'Lettere e lunghezza',
   """In Swift le stringhe non si leggono con un numero tra `[ ]`: si usano metodi come `prefix`, `suffix`, `first`, `last`:

```swift
let s = "pixel"
s.count          // 5
s.first          // "p" (opzionale: la stringa potrebbe essere vuota)
s.prefix(2)      // "pi"
s.suffix(2)      // "el"
String(s.reversed())   // "lexip"
```""",
   'let n = "Leonardo"\nprint(n.count, n.prefix(3))',
   'Completa `codice(_ nome: String)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   'func codice(_ nome: String) -> String {\n    return String(nome.prefix(3)) + String(nome.suffix(2))\n}\n',
   'eq("Leonardo", codice("Leonardo"), "Leodo")\neq("Pixel", codice("Pixel"), "Pixel")',
   ['`nome.prefix(3)` e `nome.suffix(2)`.', 'Convertili con `String(...)` prima di unirli.'], start=stub([('codice(_ nome: String) -> String', '""')])),
 L('02-confronti', 'Confrontare stringhe',
   """`==` confronta il testo. Per ignorare le maiuscole si portano entrambe in minuscolo con `lowercased()`. Gli spazi ai lati si tolgono con `trimmingCharacters(in: .whitespaces)` (serve `import Foundation`):

```swift
import Foundation

"Ciao".lowercased() == "ciao"            // true
"  re ".trimmingCharacters(in: .whitespaces)   // "re"
```""",
   'let s = "drago"\nprint(s == "drago", s.uppercased())',
   'Completa `stessaParola(_ a: String, _ b: String)`: vero se sono uguali ignorando maiuscole e spazi ai lati.',
   'import Foundation\n\nfunc stessaParola(_ a: String, _ b: String) -> Bool {\n    let x = a.trimmingCharacters(in: .whitespaces).lowercased()\n    let y = b.trimmingCharacters(in: .whitespaces).lowercased()\n    return x == y\n}\n',
   'eq("maiuscole", stessaParola("Drago", "DRAGO"), true)\neq("spazi", stessaParola("  elfo ", "Elfo"), true)\neq("diverse", stessaParola("orco", "orchi"), false)',
   ['`trimmingCharacters(in: .whitespaces)`', 'Poi `lowercased()` su entrambe.'], start='import Foundation\n\n' + stub([('stessaParola(_ a: String, _ b: String) -> Bool', 'a == b')])),
 L('03-contains', 'Cercare e sostituire',
   """```swift
import Foundation

"banana".contains("nan")                            // true
"banana".hasPrefix("ba")                            // true
"banana".hasSuffix("na")                            // true
"banana".replacingOccurrences(of: "a", with: "o")   // "bonono"
```""",
   'import Foundation\n\nlet f = "il drago rosso"\nprint(f.contains("drago"), f.hasPrefix("il"))',
   'Completa `censura(_ frase: String, _ parola: String)`: ogni occorrenza di `parola` diventa tanti `*`.',
   'import Foundation\n\nfunc censura(_ frase: String, _ parola: String) -> String {\n    return frase.replacingOccurrences(of: parola, with: String(repeating: "*", count: parola.count))\n}\n',
   'eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***")\neq("niente", censura("tutto ok", "bug"), "tutto ok")',
   ['`String(repeating: "*", count: parola.count)`', '`replacingOccurrences(of:with:)`'], start='import Foundation\n\n' + stub([('censura(_ frase: String, _ parola: String) -> String', 'frase')])),
 L('04-character', 'Scorrere le lettere: Character',
   """Una stringa è una sequenza di `Character`: si scorre con `for`. Ogni carattere ha proprietà utili:

```swift
for c in "R2D2" {
    if c.isNumber { ... }
    c.isLetter
    c.wholeNumberValue    // 2 per "2" (opzionale)
}
```""",
   'var lettere = 0\nfor c in "Ciao 42" {\n    if c.isLetter { lettere += 1 }\n}\nprint(lettere)',
   'Completa `sommaCifre(_ s: String)`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4).',
   'func sommaCifre(_ s: String) -> Int {\n    var t = 0\n    for c in s {\n        if let v = c.wholeNumberValue {\n            t += v\n        }\n    }\n    return t\n}\n',
   'eq("R2-D2", sommaCifre("R2-D2"), 4)\neq("data", sommaCifre("3/12"), 6)\neq("nessuna", sommaCifre("ciao"), 0)',
   ['`for c in s`', '`if let v = c.wholeNumberValue { t += v }`'], start=stub([('sommaCifre(_ s: String) -> Int', '-1')])),
 L('05-split', 'Spezzare e unire',
   """- `s.split(separator: " ")` spezza e **salta** i pezzi vuoti (spazi doppi)
- `parti.joined(separator: "-")` unisce

```swift
let p = "a,b,c".split(separator: ",")
p.joined(separator: " / ")   // "a / b / c"
```""",
   'let p = "rosso verde blu".split(separator: " ")\nprint(p.count, p.joined(separator: "+"))',
   'Completa `slug(_ titolo: String)`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).',
   'func slug(_ titolo: String) -> String {\n    return titolo.lowercased().split(separator: " ").joined(separator: "-")\n}\n',
   'eq("titolo", slug("  Il Drago  Rosso "), "il-drago-rosso")\neq("una parola", slug("Pixel"), "pixel")',
   ['`lowercased()` e poi `split(separator: " ")`.', '`joined(separator: "-")`'], start=stub([('slug(_ titolo: String) -> String', '""')])),
 L('06-int', 'Da testo a numero',
   """`Int("42")` prova a convertire: restituisce un **opzionale**, cioè `42` oppure `nil` se il testo non è un numero. Con `??` si dà un valore di riserva:

```swift
Int("42")          // Optional(42)
Int("ciao")        // nil
Int("ciao") ?? 0   // 0
String(7)          // "7"
```""",
   'let n = Int("12") ?? 0\nprint(n * 2)',
   'Completa `sommaTesti(_ testi: [String])`: la somma dei testi che sono numeri validi, ignorando gli altri.',
   'func sommaTesti(_ testi: [String]) -> Int {\n    var t = 0\n    for x in testi {\n        t += Int(x) ?? 0\n    }\n    return t\n}\n',
   'eq("misti", sommaTesti(["3", "ciao", "4", ""]), 7)\neq("negativi", sommaTesti(["-2", "5"]), 3)',
   ['`Int(x) ?? 0`', 'Somma in un ciclo.'], start=stub([('sommaTesti(_ testi: [String]) -> Int', '-1')])),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `acronimo(_ frase: String) -> String`: le iniziali maiuscole.', 'eq("PNG", acronimo("portable network graphics"), "PNG")\neq("spazi", acronimo("  ciao  mondo "), "CM")', ['`frase.split(separator: " ")`', 'Per ogni parola, `p.prefix(1).uppercased()`.']),
   ('Aggiungi `palindroma(_ s: String) -> Bool` (ignora spazi e maiuscole).', 'eq("Anna", palindroma("Anna"), true)\neq("frase", palindroma("I topi non avevano nipoti"), true)\neq("no", palindroma("pixel"), false)', ['Togli gli spazi: `s.lowercased().split(separator: " ").joined()`.', 'Confrontala con `String(p.reversed())`.']),
   ('Aggiungi `contaVocali(_ s: String) -> Int` (a, e, i, o, u, ignorando le maiuscole).', 'eq("vocali", contaVocali("PixelCode"), 4)\neq("nessuna", contaVocali("xyz"), 0)', ['`for c in s.lowercased()`', '`if "aeiou".contains(c)`']),
 ], 'func acronimo(_ frase: String) -> String {\n    var r = ""\n    for p in frase.split(separator: " ") {\n        r += p.prefix(1).uppercased()\n    }\n    return r\n}\n\nfunc palindroma(_ s: String) -> Bool {\n    let p = s.lowercased().split(separator: " ").joined()\n    return p == String(p.reversed())\n}\n\nfunc contaVocali(_ s: String) -> Int {\n    var n = 0\n    for c in s.lowercased() {\n        if "aeiou".contains(c) {\n            n += 1\n        }\n    }\n    return n\n}\n', SCRIVI))

# ------------------------------------------------------------ 6
sec('Array', 'array, scorrere con indici, append e remove, insert, sorted, contains e firstIndex', [
 L('01-array', 'Array',
   """Un **array** è una lista ordinata. Gli indici partono da 0:

```swift
let voti = [7, 9, 6]
voti[0]         // 7
voti.count      // 3
voti.isEmpty    // false
voti.last       // 6 (opzionale)
```""",
   'let n = [4, 8, 15]\nprint(n[1] + n[2])',
   'Completa `ultimo(_ v: [Int])`: l\'ultimo elemento, oppure -1 se l\'array è vuoto.',
   'func ultimo(_ v: [Int]) -> Int {\n    if v.isEmpty {\n        return -1\n    }\n    return v[v.count - 1]\n}\n',
   'eq("tre", ultimo([4, 8, 15]), 15)\neq("vuoto", ultimo([]), -1)',
   ['`v.isEmpty`', 'L\'ultimo è `v[v.count - 1]` (oppure `v.last ?? -1`).'], start=stub([('ultimo(_ v: [Int]) -> Int', '0')])),
 L('02-enumerated', 'Scorrere con gli indici',
   """```swift
for v in voti { print(v) }
for i in 0..<voti.count { print(i, voti[i]) }
for (i, v) in voti.enumerated() { print(i, v) }
```""",
   'let zaino = ["spada", "mappa"]\nfor (i, o) in zaino.enumerated() {\n    print("\\(i + 1). \\(o)")\n}',
   'Completa `posizioniPari(_ v: [Int])`: la somma degli elementi nelle posizioni pari (0, 2, 4…), usando `enumerated()`.',
   'func posizioniPari(_ v: [Int]) -> Int {\n    var s = 0\n    for (i, x) in v.enumerated() {\n        if i % 2 == 0 {\n            s += x\n        }\n    }\n    return s\n}\n',
   'eq("cinque", posizioniPari([10, 1, 20, 2, 30]), 60)\neq("vuoto", posizioniPari([]), 0)',
   ['`for (i, x) in v.enumerated()`', 'Somma solo se `i % 2 == 0`.'], start=stub([('posizioniPari(_ v: [Int]) -> Int', '-1')])),
 L('03-append', 'Aggiungere: append',
   """Un array dichiarato con `var` si può modificare:

```swift
var zaino: [String] = []
zaino.append("spada")
zaino += ["mappa", "corda"]
```""",
   'var n = [1, 2]\nn.append(3)\nprint(n)',
   'Completa `pari(_ numeri: [Int])`: un nuovo array con i soli pari (con un ciclo e `append`).',
   'func pari(_ numeri: [Int]) -> [Int] {\n    var r: [Int] = []\n    for n in numeri {\n        if n % 2 == 0 {\n            r.append(n)\n        }\n    }\n    return r\n}\n',
   'eq("pari", pari([1, 2, 3, 4, 6]), [2, 4, 6])\neq("nessuno", pari([1, 3]), [])',
   ['`var r: [Int] = []`', '`r.append(n)` se è pari.'], start=stub([('pari(_ numeri: [Int]) -> [Int]', 'numeri')])),
 L('04-remove', 'Togliere e inserire',
   """```swift
lista.insert(x, at: 0)     // inserisce in testa
lista.remove(at: 0)        // toglie il primo e lo restituisce
lista.removeFirst()        // uguale
lista[1] = y               // sostituisce
```""",
   'var c = ["Ada", "Bob"]\nc.insert("Zoe", at: 0)\nprint(c)',
   'Completa `turno(_ coda: inout [String], _ nuovo: String)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.',
   'func turno(_ coda: inout [String], _ nuovo: String) -> String {\n    coda.append(nuovo)\n    return coda.removeFirst()\n}\n',
   'var c = ["Ada", "Bob"]\neq("esce il primo", turno(&c, "Cid"), "Ada")\neq("coda", c, ["Bob", "Cid"])',
   ['`coda.append(nuovo)`', '`removeFirst()` restituisce l\'elemento tolto.'], start='func turno(_ coda: inout [String], _ nuovo: String) -> String {\n    // scrivi qui\n    return ""\n}\n'),
 L('05-sorted', 'Ordinare',
   """- `v.sorted()` restituisce un **nuovo** array ordinato; `v.sorted(by: >)` decrescente
- `v.sort()` ordina sul posto (serve un `var`)
- `Array(v.prefix(3))` prende i primi 3""",
   'let v = [5, 20, 3]\nprint(v.sorted(), v)',
   'Completa `podio(_ punteggi: [Int])`: i 3 punteggi più alti, dal più alto.',
   'func podio(_ punteggi: [Int]) -> [Int] {\n    return Array(punteggi.sorted(by: >).prefix(3))\n}\n',
   'let p = [40, 90, 10, 70, 85]\neq("podio", podio(p), [90, 85, 70])\neq("originale", p, [40, 90, 10, 70, 85])',
   ['`sorted(by: >)`', 'Poi `Array(... .prefix(3))`.'], start=stub([('podio(_ punteggi: [Int]) -> [Int]', 'punteggi')])),
 L('06-contains', 'Cercare: contains e firstIndex',
   """```swift
zaino.contains("spada")          // true se c'è
zaino.firstIndex(of: "mappa")    // la posizione, oppure nil
voti.max()                       // opzionale
```""",
   'let v = [3, 9, 2, 9]\nprint(v.contains(9), v.firstIndex(of: 9) ?? -1, v.max() ?? 0)',
   'Completa `ordinateUniche(_ parole: [String])`: senza doppioni (con `contains`), in ordine alfabetico.',
   'func ordinateUniche(_ parole: [String]) -> [String] {\n    var r: [String] = []\n    for p in parole {\n        if !r.contains(p) {\n            r.append(p)\n        }\n    }\n    return r.sorted()\n}\n',
   'eq("uniche", ordinateUniche(["mappa", "corda", "mappa", "arco"]), ["arco", "corda", "mappa"])',
   ['Aggiungi solo se `!r.contains(p)`.', 'Alla fine `r.sorted()`.'], start=stub([('ordinateUniche(_ parole: [String]) -> [String]', 'parole')])),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Scrivi `media(_ v: [Int]) -> Double` (0 se vuoto).', 'eq("media", media([6, 7, 8, 10]), 7.75)\neq("vuoto", media([]), 0.0)', ['`v.isEmpty`', 'Somma e dividi con `Double(...)`.']),
   ('Aggiungi `conta(_ v: [Int], _ x: Int) -> Int`.', 'eq("tre 1", conta([1, 3, 1, 1], 1), 3)\neq("nessuno", conta([2], 9), 0)', ['Un ciclo e un contatore.', 'Confronta `n == x`.']),
   ('Aggiungi `unisciOrdinate(_ a: [Int], _ b: [Int]) -> [Int]`: tutti gli elementi, ordinati.', 'eq("unite", unisciOrdinate([5, 1], [3, 9]), [1, 3, 5, 9])', ['`a + b` unisce due array.', 'Poi `.sorted()`.']),
 ], 'func media(_ v: [Int]) -> Double {\n    if v.isEmpty { return 0 }\n    var s = 0\n    for x in v { s += x }\n    return Double(s) / Double(v.count)\n}\n\nfunc conta(_ v: [Int], _ x: Int) -> Int {\n    var c = 0\n    for n in v where n == x {\n        c += 1\n    }\n    return c\n}\n\nfunc unisciOrdinate(_ a: [Int], _ b: [Int]) -> [Int] {\n    return (a + b).sorted()\n}\n', SCRIVI))

# ------------------------------------------------------------ 7
sec('Dizionari e insiemi', 'dizionari, valori che mancano, contare, scorrere, Set', [
 L('01-dizionari', 'Dizionari',
   """Un dizionario associa chiavi e valori:

```swift
var prezzi = ["spada": 50, "arco": 30]
prezzi["scudo"] = 40      // aggiunge
prezzi["arco"] = nil      // toglie
prezzi.count
```""",
   'let capitali = ["Italia": "Roma"]\nprint(capitali["Italia"] ?? "?")',
   'Completa `drago()`: crea un dizionario con `"vita"` → 100 e `"forza"` → 12, porta la vita a 70, aggiungi `"livello"` → 5 e restituiscilo.',
   'func drago() -> [String: Int] {\n    var d = ["vita": 100, "forza": 12]\n    d["vita"] = 70\n    d["livello"] = 5\n    return d\n}\n',
   'eq("drago", drago(), ["vita": 70, "forza": 12, "livello": 5])',
   ['`var d = ["vita": 100, "forza": 12]`', '`d["livello"] = 5`'], start=stub([('drago() -> [String: Int]', '[:]')])),
 L('02-opzionali', 'Valori che mancano: ?? e default',
   """`dizionario[chiave]` restituisce un **opzionale**: il valore, oppure `nil` se la chiave non c'è. Due modi per avere un valore sicuro:

```swift
prezzi["scudo"] ?? 0               // 0 se manca
prezzi["scudo", default: 0]        // uguale
```""",
   'let p = ["mela": 1]\nprint(p["pera"] ?? -1)',
   'Completa `prezzo(_ listino: [String: Int], _ oggetto: String)`: il prezzo oppure -1.',
   'func prezzo(_ listino: [String: Int], _ oggetto: String) -> Int {\n    return listino[oggetto] ?? -1\n}\n',
   'let l = ["spada": 50, "sasso": 0]\neq("presente", prezzo(l, "spada"), 50)\neq("gratis", prezzo(l, "sasso"), 0)\neq("assente", prezzo(l, "arco"), -1)',
   ['`listino[oggetto] ?? -1`', 'Una sola riga!'], start=stub([('prezzo(_ listino: [String: Int], _ oggetto: String) -> Int', '0')])),
 L('03-contare', 'Contare con un dizionario',
   """Con `default:` contare è facile:

```swift
var c: [String: Int] = [:]
for p in parole {
    c[p, default: 0] += 1
}
```""",
   'var c: [Character: Int] = [:]\nfor l in "mamma" {\n    c[l, default: 0] += 1\n}\nprint(c["m"] ?? 0)',
   'Completa `contaParole(_ frase: String)`: parola (minuscola) → quante volte compare.',
   'func contaParole(_ frase: String) -> [String: Int] {\n    var c: [String: Int] = [:]\n    for p in frase.lowercased().split(separator: " ") {\n        c[String(p), default: 0] += 1\n    }\n    return c\n}\n',
   'eq("conteggi", contaParole("Il gatto e il topo"), ["il": 2, "gatto": 1, "e": 1, "topo": 1])',
   ['Le parole di `split` vanno convertite con `String(p)`.', '`c[String(p), default: 0] += 1`'], start=stub([('contaParole(_ frase: String) -> [String: Int]', '[:]')])),
 L('04-scorrere', 'Scorrere un dizionario',
   """Un dizionario non ha un ordine preciso: per scorrerlo in ordine si ordinano le chiavi.

```swift
for (nome, voto) in voti { print(nome, voto) }
for nome in voti.keys.sorted() { print(nome, voti[nome]!) }
```

Il `!` "apre" un opzionale quando sei **sicuro** che non sia `nil`.""",
   'let m = ["b": 2, "a": 1]\nfor k in m.keys.sorted() {\n    print(k, m[k]!)\n}',
   'Completa `promossi(_ voti: [String: Int])`: i nomi con voto almeno 6, in ordine alfabetico.',
   'func promossi(_ voti: [String: Int]) -> [String] {\n    var r: [String] = []\n    for nome in voti.keys.sorted() {\n        if voti[nome]! >= 6 {\n            r.append(nome)\n        }\n    }\n    return r\n}\n',
   'eq("promossi", promossi(["Zoe": 7, "Bob": 5, "Ada": 6, "Cid": 10]), ["Ada", "Cid", "Zoe"])',
   ['`for nome in voti.keys.sorted()`', '`voti[nome]!` è sicuro: la chiave c\'è.'], start=stub([('promossi(_ voti: [String: Int]) -> [String]', '[]')])),
 L('05-set', 'Insiemi: Set',
   """Un `Set` non ha doppioni e non ha ordine:

```swift
var visti: Set<String> = []
visti.insert("a")
visti.contains("a")      // true
Set([1, 2]).intersection([2, 3])   // [2]
Set([1, 2, 3]).subtracting([2])    // [1, 3]
```""",
   'let l = Set("mamma")\nprint(l.count)',
   'Completa `primoRipetuto(_ v: [String]) -> String?`: il primo elemento che compare per la seconda volta, oppure `nil`.',
   'func primoRipetuto(_ v: [String]) -> String? {\n    var visti: Set<String> = []\n    for x in v {\n        if visti.contains(x) {\n            return x\n        }\n        visti.insert(x)\n    }\n    return nil\n}\n',
   'eq("ripetuto", primoRipetuto(["a", "b", "c", "b", "a"]), "b")\neq("nessuno", primoRipetuto(["x", "y"]), nil)',
   ['Se `visti.contains(x)`, l\'hai trovato.', '`String?` vuol dire che può essere `nil`.'], start=stub([('primoRipetuto(_ v: [String]) -> String?', '""')])),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in dizionari.', [
   ('Scrivi `perIniziale(_ nomi: [String]) -> [Character: [String]]` (nell\'ordine originale).', 'let g = perIniziale(["Ada", "Bob", "Alan"])\neq("A", g["A"] ?? [], ["Ada", "Alan"])\neq("B", g["B"] ?? [], ["Bob"])', ['`n.first!` è l\'iniziale.', '`g[n.first!, default: []].append(n)`']),
   ('Aggiungi `piuFrequente(_ v: [String]) -> String?` (a parità, il primo in ordine alfabetico).', 'eq("frequente", piuFrequente(["b", "a", "b", "a", "c"]), "a")', ['Conta, poi scorri `keys.sorted()`.', 'Aggiorna solo se il conteggio è strettamente maggiore.']),
   ('Aggiungi `mancanti(_ richiesti: [String], _ posseduti: [String]) -> [String]`: i richiesti non posseduti, ordinati e senza doppioni.', 'eq("mancanti", mancanti(["mappa", "corda", "torcia", "mappa"], ["corda"]), ["mappa", "torcia"])', ['`Set(richiesti).subtracting(posseduti)`', 'Poi `.sorted()`.']),
 ], 'func perIniziale(_ nomi: [String]) -> [Character: [String]] {\n    var g: [Character: [String]] = [:]\n    for n in nomi {\n        g[n.first!, default: []].append(n)\n    }\n    return g\n}\n\nfunc piuFrequente(_ v: [String]) -> String? {\n    var c: [String: Int] = [:]\n    for x in v { c[x, default: 0] += 1 }\n    var best: String? = nil\n    var n = 0\n    for k in c.keys.sorted() {\n        if c[k]! > n {\n            best = k\n            n = c[k]!\n        }\n    }\n    return best\n}\n\nfunc mancanti(_ richiesti: [String], _ posseduti: [String]) -> [String] {\n    return Set(richiesti).subtracting(posseduti).sorted()\n}\n', SCRIVI))

# ------------------------------------------------------------ 8
sec('Struct e classi', 'struct, metodi, mutating, proprietà calcolate, class e riferimenti, CustomStringConvertible', [
 L('01-struct', 'Struct',
   """Una `struct` raggruppa dati. Swift crea da solo l'**inizializzatore** con tutte le proprietà:

```swift
struct Eroe {
    let nome: String
    var vita = 100
}
var ada = Eroe(nome: "Ada")
ada.vita -= 10
```""",
   'struct Punto {\n    var x: Int\n    var y: Int\n}\nlet p = Punto(x: 3, y: 4)\nprint(p.x + p.y)',
   'Crea la `struct Pozione` con `nome` (costante), `potenza` (costante) e `usata` (variabile, predefinito `false`).',
   'struct Pozione {\n    let nome: String\n    let potenza: Int\n    var usata = false\n}\n',
   'var pz = Pozione(nome: "cura", potenza: 20)\neq("nome", pz.nome, "cura")\neq("potenza", pz.potenza, 20)\neq("non usata", pz.usata, false)\npz.usata = true\neq("usata", pz.usata, true)',
   ['`let` per le costanti, `var` per ciò che cambia.', '`var usata = false`'], start='// scrivi qui la struct Pozione\n'),
 L('02-metodi', 'Metodi',
   """Le funzioni dentro una struct (**metodi**) usano le sue proprietà:

```swift
struct Rettangolo {
    let base: Int
    let altezza: Int
    func area() -> Int { base * altezza }
}
Rettangolo(base: 3, altezza: 4).area()   // 12
```

Se una funzione è una sola espressione, il `return` si può omettere.""",
   'struct Moneta {\n    let valore: Int\n    func doppio() -> Int { valore * 2 }\n}',
   'Crea la `struct Rettangolo` (base, altezza) con i metodi `area()`, `perimetro()` e `quadrato()`.',
   'struct Rettangolo {\n    let base: Int\n    let altezza: Int\n\n    func area() -> Int { base * altezza }\n\n    func perimetro() -> Int { 2 * (base + altezza) }\n\n    func quadrato() -> Bool { base == altezza }\n}\n',
   'let r = Rettangolo(base: 3, altezza: 4)\neq("area", r.area(), 12)\neq("perimetro", r.perimetro(), 14)\neq("non quadrato", r.quadrato(), false)\neq("quadrato", Rettangolo(base: 2, altezza: 2).quadrato(), true)',
   ['I metodi vanno tra le `{ }` della struct.', 'Usano direttamente `base` e `altezza`.'], start='// scrivi qui la struct Rettangolo\n'),
 L('03-mutating', 'Modificare se stessa: mutating',
   """I metodi di una struct **non** possono cambiarne le proprietà, a meno che siano `mutating`. `private(set)` permette di leggere ma non scrivere da fuori:

```swift
struct Conto {
    private(set) var saldo = 0
    mutating func deposita(_ x: Int) {
        saldo += x
    }
}
```""",
   'struct Contatore {\n    var n = 0\n    mutating func incrementa() { n += 1 }\n}',
   'Crea la `struct Eroe` con `nome` e `vita` (`private(set)`, parte da 100) e i metodi `colpito(_ danno: Int)` (minimo 0) e `cura(_ n: Int)` (massimo 100).',
   'struct Eroe {\n    let nome: String\n    private(set) var vita = 100\n\n    init(nome: String) {\n        self.nome = nome\n    }\n\n    mutating func colpito(_ danno: Int) {\n        vita = max(vita - danno, 0)\n    }\n\n    mutating func cura(_ n: Int) {\n        vita = min(vita + n, 100)\n    }\n}\n',
   'var e = Eroe(nome: "Ada")\ne.colpito(30)\neq("colpo", e.vita, 70)\ne.cura(50)\neq("massimo 100", e.vita, 100)\ne.colpito(500)\neq("minimo 0", e.vita, 0)',
   ['Con `private(set)` serve un `init(nome:)` scritto da te.', 'I metodi che cambiano `vita` sono `mutating`.'], start='struct Eroe {\n    // scrivi qui\n}\n'),
 L('04-calcolate', 'Proprietà calcolate',
   """Una **proprietà calcolata** non memorizza un valore: lo calcola ogni volta che la leggi.

```swift
struct Cerchio {
    var raggio: Double
    var diametro: Double { raggio * 2 }
}
Cerchio(raggio: 3).diametro   // 6.0 (senza parentesi!)
```""",
   'struct Temperatura {\n    var celsius: Double\n    var fahrenheit: Double { celsius * 9 / 5 + 32 }\n}',
   'Crea la `struct Oggetto` con `nome`, `prezzo` e `quantita` e la proprietà calcolata `totale`.',
   'struct Oggetto {\n    let nome: String\n    let prezzo: Int\n    var quantita: Int\n\n    var totale: Int {\n        prezzo * quantita\n    }\n}\n',
   'var o = Oggetto(nome: "pozione", prezzo: 5, quantita: 3)\neq("totale", o.totale, 15)\no.quantita = 10\neq("ricalcolato", o.totale, 50)',
   ['`var totale: Int { prezzo * quantita }`', 'Si legge senza parentesi.'], start='// scrivi qui la struct Oggetto\n'),
 L('05-class', 'Classi e riferimenti',
   """Una `class` somiglia a una struct, ma ha due differenze importanti:

- serve scrivere l'`init`
- è un **riferimento**: copiarla non crea un nuovo oggetto, entrambe le variabili indicano lo stesso!

```swift
class Forziere {
    var oro: Int
    init(oro: Int) { self.oro = oro }
}
let a = Forziere(oro: 10)
let b = a
b.oro = 99     // anche a.oro ora è 99
```

Con una struct, invece, `b` sarebbe una **copia**.""",
   'struct S { var n = 0 }\nclass C { var n = 0 }\nvar s1 = S()\nvar s2 = s1\ns2.n = 5\nlet c1 = C()\nlet c2 = c1\nc2.n = 5\nprint(s1.n, c1.n)',
   'Crea la classe `Squadra` con `var membri: [String]` (parte vuota, `init()` senza parametri) e il metodo `aggiungi(_ nome: String)`. Poi la funzione `iscrivi(_ s: Squadra, _ nome: String)` che chiama `aggiungi`: siccome è una classe, la modifica si vedrà fuori.',
   'class Squadra {\n    var membri: [String]\n\n    init() {\n        membri = []\n    }\n\n    func aggiungi(_ nome: String) {\n        membri.append(nome)\n    }\n}\n\nfunc iscrivi(_ s: Squadra, _ nome: String) {\n    s.aggiungi(nome)\n}\n',
   'let sq = Squadra()\nlet stessa = sq\niscrivi(sq, "Ada")\nstessa.aggiungi("Bob")\neq("membri", sq.membri, ["Ada", "Bob"])\ncheck("stesso oggetto", sq === stessa, "le due variabili indicano lo stesso oggetto")',
   ['`class Squadra { var membri: [String]; init() { membri = [] } ... }`', 'Nelle classi i metodi non servono `mutating`.'], start='// scrivi qui la classe Squadra e la funzione iscrivi\n'),
 L('06-description', 'Descrivere un oggetto',
   """Per decidere come un tipo si stampa, lo si fa conformare al protocollo `CustomStringConvertible`, dando la proprietà `description`:

```swift
struct Oro: CustomStringConvertible {
    let n: Int
    var description: String { "\\(n) oro" }
}
print(Oro(n: 5))    // 5 oro
```""",
   'struct Gemma: CustomStringConvertible {\n    let colore: String\n    var description: String { "gemma \\(colore)" }\n}\nprint(Gemma(colore: "rossa"))',
   'Crea la `struct Mostro: CustomStringConvertible` con `nome` e `livello`, la cui `description` è ad esempio `Slime (lv 3)`.',
   'struct Mostro: CustomStringConvertible {\n    let nome: String\n    let livello: Int\n\n    var description: String {\n        "\\(nome) (lv \\(livello))"\n    }\n}\n',
   'eq("description", Mostro(nome: "Slime", livello: 3).description, "Slime (lv 3)")\neq("interpolazione", "\\(Mostro(nome: "Topo", livello: 1))", "Topo (lv 1)")',
   ['`struct Mostro: CustomStringConvertible`', '`var description: String { ... }`'], start='// scrivi qui la struct Mostro\n'),
], B('Boss: l\'arena degli oggetti', 'Nell\'arena combattono oggetti.', [
   ('Crea la classe `Combattente` con `nome`, `vita` (`private(set)`), `forza`, l\'`init(nome:vita:forza:)` e i metodi `vivo() -> Bool` e `subisci(_ d: Int)` (vita minima 0).', 'let c = Combattente(nome: "A", vita: 30, forza: 10)\nc.subisci(12)\neq("vita", c.vita, 18)\nc.subisci(100)\neq("minimo 0", c.vita, 0)\neq("sconfitto", c.vivo(), false)', ['Una `class` con il suo `init`.', '`vita = max(vita - d, 0)`']),
   ('Aggiungi `colpisci(_ altro: Combattente)` e conformala a `CustomStringConvertible` → `"A: 30 PV"`.', 'let a = Combattente(nome: "A", vita: 30, forza: 10)\nlet b = Combattente(nome: "B", vita: 15, forza: 4)\na.colpisci(b)\neq("colpo", b.vita, 5)\neq("description", a.description, "A: 30 PV")', ['`altro.subisci(forza)`', '`var description: String { ... }`']),
   ('Scrivi la funzione `duello(_ a: Combattente, _ b: Combattente) -> String`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", duello(Combattente(nome: "Ada", vita: 20, forza: 8), Combattente(nome: "Bob", vita: 30, forza: 5)), "Ada")', ['`while a.vivo() && b.vivo()`', 'b risponde solo se è vivo.']),
 ], 'class Combattente: CustomStringConvertible {\n    let nome: String\n    private(set) var vita: Int\n    let forza: Int\n\n    init(nome: String, vita: Int, forza: Int) {\n        self.nome = nome\n        self.vita = vita\n        self.forza = forza\n    }\n\n    func vivo() -> Bool { vita > 0 }\n\n    func subisci(_ d: Int) {\n        vita = max(vita - d, 0)\n    }\n\n    func colpisci(_ altro: Combattente) {\n        altro.subisci(forza)\n    }\n\n    var description: String { "\\(nome): \\(vita) PV" }\n}\n\nfunc duello(_ a: Combattente, _ b: Combattente) -> String {\n    while a.vivo() && b.vivo() {\n        a.colpisci(b)\n        if b.vivo() { b.colpisci(a) }\n    }\n    return a.vivo() ? a.nome : b.nome\n}\n',
   '// scrivi qui la classe Combattente e la funzione duello\n'))

# ------------------------------------------------------------ 9
sec('Protocolli ed errori', 'ereditarietà e override, protocolli, extension, enum con valori associati, throws e do/catch, guard', [
 L('01-ereditarieta', 'Ereditarietà e override',
   """Una classe può **ereditare** da un'altra (le struct no). La figlia ridefinisce i metodi con `override` e chiama l'init della madre con `super.init`:

```swift
class Personaggio {
    let nome: String
    init(nome: String) { self.nome = nome }
    func attacco() -> Int { 1 }
}

class Mago: Personaggio {
    var mana = 50
    override func attacco() -> Int { 5 }
}
```""",
   'class Animale {\n    func verso() -> String { "..." }\n}\nclass Gatto: Animale {\n    override func verso() -> String { "miao" }\n}\nlet a: Animale = Gatto()\nprint(a.verso())',
   'Data la classe `Personaggio`, crea `Mago` con `var mana = 50`, il metodo `incanta(_ costo: Int) -> Bool` e `attacco()` che vale 5.',
   'class Personaggio {\n    let nome: String\n    init(nome: String) { self.nome = nome }\n    func saluta() -> String { "Ciao, sono \\(nome)" }\n    func attacco() -> Int { 1 }\n}\n\nclass Mago: Personaggio {\n    var mana = 50\n\n    func incanta(_ costo: Int) -> Bool {\n        if costo > mana { return false }\n        mana -= costo\n        return true\n    }\n\n    override func attacco() -> Int { 5 }\n}\n',
   'let m = Mago(nome: "Merlo")\neq("saluta ereditato", m.saluta(), "Ciao, sono Merlo")\neq("incanta", m.incanta(20), true)\neq("mana", m.mana, 30)\neq("non basta", m.incanta(40), false)\nlet pg: Personaggio = m\neq("attacco", pg.attacco(), 5)',
   ['`class Mago: Personaggio`', 'L\'init di `Personaggio` viene ereditato da solo.'],
   start='class Personaggio {\n    let nome: String\n    init(nome: String) { self.nome = nome }\n    func saluta() -> String { "Ciao, sono \\(nome)" }\n    func attacco() -> Int { 1 }\n}\n\n// scrivi qui la classe Mago\n'),
 L('02-protocolli', 'Protocolli',
   """Un **protocollo** elenca ciò che un tipo promette di avere. Lo possono adottare struct, classi ed enum, e un tipo può adottarne più di uno:

```swift
protocol Forma {
    func area() -> Double
}
struct Quadrato: Forma {
    let lato: Double
    func area() -> Double { lato * lato }
}
let forme: [Forma] = [Quadrato(lato: 2)]
```""",
   'protocol Saluto {\n    func ciao() -> String\n}\nstruct Gatto: Saluto {\n    func ciao() -> String { "miao" }\n}',
   'Crea il protocollo `Forma` con `area() -> Double`, le struct `Cerchio(r)` (area `3.14 * r * r`) e `Rett(b, h)`, e la funzione `areaTotale(_ forme: [Forma]) -> Double`.',
   'protocol Forma {\n    func area() -> Double\n}\n\nstruct Cerchio: Forma {\n    let r: Double\n    func area() -> Double { 3.14 * r * r }\n}\n\nstruct Rett: Forma {\n    let b: Double\n    let h: Double\n    func area() -> Double { b * h }\n}\n\nfunc areaTotale(_ forme: [Forma]) -> Double {\n    var t = 0.0\n    for f in forme {\n        t += f.area()\n    }\n    return t\n}\n',
   'eq("cerchio", Cerchio(r: 10).area(), 314.0)\neq("totale", areaTotale([Cerchio(r: 10), Rett(b: 2, h: 3)]), 320.0)\neq("vuoto", areaTotale([]), 0.0)',
   ['`protocol Forma { func area() -> Double }`', '`struct Cerchio: Forma { ... }`'], start='// scrivi qui il protocollo, le struct e areaTotale\n'),
 L('03-extension', 'Estendere i tipi: extension',
   """Con `extension` puoi **aggiungere** metodi e proprietà a tipi che esistono già, anche `Int` o `String`:

```swift
extension Int {
    var pari: Bool { self % 2 == 0 }
    func volte(_ s: String) -> String { String(repeating: s, count: self) }
}
4.pari          // true
3.volte("ab")   // "ababab"
```""",
   'extension String {\n    func urla() -> String { uppercased() + "!" }\n}\nprint("ciao".urla())',
   'Aggiungi a `String` la proprietà calcolata `vocali: Int` (quante a, e, i, o, u, ignorando le maiuscole) e a `Int` il metodo `cifre() -> [Int]` (`2024.cifre()` → `[2, 0, 2, 4]`).',
   'extension String {\n    var vocali: Int {\n        var n = 0\n        for c in lowercased() where "aeiou".contains(c) {\n            n += 1\n        }\n        return n\n    }\n}\n\nextension Int {\n    func cifre() -> [Int] {\n        var r: [Int] = []\n        for c in String(self) {\n            r.append(c.wholeNumberValue!)\n        }\n        return r\n    }\n}\n',
   'eq("vocali", "PixelCode".vocali, 4)\neq("nessuna", "xyz".vocali, 0)\neq("cifre", 2024.cifre(), [2, 0, 2, 4])',
   ['`extension String { var vocali: Int { ... } }`', 'Dentro, `self` è il valore stesso.'], start='// scrivi qui le estensioni\n'),
 L('04-enum', 'Enum con valori associati',
   """Un `enum` elenca dei casi. In Swift ogni caso può **portare con sé dei valori**, che lo `switch` estrae con `let`:

```swift
enum Mossa {
    case attacco(danno: Int)
    case cura(Int)
    case fuga
}

switch m {
case .attacco(let d): ...
case .cura(let p): ...
case .fuga: ...
}
```""",
   'enum Direzione { case nord, est, sud, ovest }\nlet d = Direzione.est\nif d == .est { print("verso est") }',
   'Dato `enum Mossa`, scrivi `applica(_ vita: Int, _ m: Mossa) -> Int`: l\'attacco toglie il danno, la cura aggiunge i punti, la fuga lascia la vita com\'è.',
   'enum Mossa {\n    case attacco(danno: Int)\n    case cura(Int)\n    case fuga\n}\n\nfunc applica(_ vita: Int, _ m: Mossa) -> Int {\n    switch m {\n    case .attacco(let d):\n        return vita - d\n    case .cura(let p):\n        return vita + p\n    case .fuga:\n        return vita\n    }\n}\n',
   'eq("attacco", applica(50, .attacco(danno: 12)), 38)\neq("cura", applica(50, .cura(5)), 55)\neq("fuga", applica(50, .fuga), 50)',
   ['`case .attacco(let d): return vita - d`', 'Lo `switch` deve coprire tutti i casi.'],
   start='enum Mossa {\n    case attacco(danno: Int)\n    case cura(Int)\n    case fuga\n}\n\n// scrivi qui la funzione applica\n'),
 L('05-throws', 'Errori: throws e do/catch',
   """Una funzione che può fallire si marca `throws` e lancia un errore con `throw`. Gli errori sono di solito un `enum` che adotta `Error`. Chi la chiama usa `try` dentro un `do`/`catch`, oppure `try?` che trasforma l'errore in `nil`:

```swift
enum ErroreBanca: Error {
    case saldoInsufficiente
}

func preleva(_ saldo: Int, _ x: Int) throws -> Int {
    if x > saldo { throw ErroreBanca.saldoInsufficiente }
    return saldo - x
}

do {
    let s = try preleva(10, 50)
} catch {
    print("errore!")
}
let s = try? preleva(10, 50)   // nil
```""",
   'enum E: Error { case male }\nfunc f() throws -> Int { throw E.male }\nprint((try? f()) ?? -1)',
   'Crea `enum ErroreBanca: Error` con il caso `saldoInsufficiente`, la funzione `preleva(_ saldo: Int, _ importo: Int) throws -> Int`, e `prelevaOZero(_ saldo: Int, _ importo: Int) -> Int` che usa `try?` e restituisce 0 in caso di errore.',
   'enum ErroreBanca: Error {\n    case saldoInsufficiente\n}\n\nfunc preleva(_ saldo: Int, _ importo: Int) throws -> Int {\n    if importo > saldo {\n        throw ErroreBanca.saldoInsufficiente\n    }\n    return saldo - importo\n}\n\nfunc prelevaOZero(_ saldo: Int, _ importo: Int) -> Int {\n    return (try? preleva(saldo, importo)) ?? 0\n}\n',
   'eq("prelievo", try! preleva(100, 30), 70)\nvar preso = false\ndo {\n    _ = try preleva(10, 50)\n} catch ErroreBanca.saldoInsufficiente {\n    preso = true\n} catch {\n}\ncheck("errore", preso, "serve throw ErroreBanca.saldoInsufficiente")\neq("o zero", prelevaOZero(10, 50), 0)\neq("ok", prelevaOZero(10, 4), 6)',
   ['`throw ErroreBanca.saldoInsufficiente`', '`(try? preleva(saldo, importo)) ?? 0`'], start='// scrivi qui l\'errore e le funzioni\n'),
 L('06-guard', 'Uscire presto: guard',
   """`guard` controlla una condizione e, se è **falsa**, esce subito (con `return` o `throw`). Con `guard let` si apre un opzionale e il valore resta disponibile **dopo**:

```swift
func iniziale(_ s: String) -> String {
    guard let c = s.first else {
        return "?"
    }
    return String(c)
}
```""",
   'func dimezza(_ n: Int) -> Int? {\n    guard n % 2 == 0 else { return nil }\n    return n / 2\n}\nprint(dimezza(8) ?? -1, dimezza(7) ?? -1)',
   'Scrivi `etaValida(_ testo: String) -> Int?` usando `guard`: converte il testo in `Int` e restituisce `nil` se non è un numero o se non è tra 0 e 130.',
   'func etaValida(_ testo: String) -> Int? {\n    guard let n = Int(testo) else {\n        return nil\n    }\n    guard n >= 0 && n <= 130 else {\n        return nil\n    }\n    return n\n}\n',
   'eq("valida", etaValida("42"), 42)\neq("testo", etaValida("ciao"), nil)\neq("negativa", etaValida("-3"), nil)\neq("troppo", etaValida("200"), nil)',
   ['`guard let n = Int(testo) else { return nil }`', 'Un secondo `guard` per l\'intervallo.'], start=stub([('etaValida(_ testo: String) -> Int?', 'Int(testo)')])),
], B('Boss: lo zoo polimorfico', 'Nello zoo ogni animale fa a modo suo.', [
   ('Crea il protocollo `Animale` con `var nome: String { get }` e `func verso() -> String`, un\'`extension Animale` con `func presentati() -> String` → `"NOME fa VERSO"`, e le struct `Gatto` (`"miao"`) e `Cane` (`"bau"`).', 'eq("gatto", Gatto(nome: "Micio").presentati(), "Micio fa miao")\nlet an: Animale = Cane(nome: "Fido")\neq("cane", an.verso(), "bau")', ['Le struct hanno `let nome: String`.', 'Un\'estensione di un protocollo dà un metodo a tutti.']),
   ('Crea `enum ErroreZoo: Error` con `sconosciuto(String)` e `crea(_ tipo: String, _ nome: String) throws -> Animale`: `"gatto"` o `"cane"`, altrimenti lancia l\'errore.', 'eq("crea", try! crea("gatto", "Tom").presentati(), "Tom fa miao")\ncheck("sconosciuto", (try? crea("pesce", "Nemo")) == nil, "per un tipo sconosciuto serve un errore")', ['Uno `switch` con `default: throw ErroreZoo.sconosciuto(tipo)`.', 'Ricorda `throws` nella firma.']),
   ('Aggiungi `creaTutti(_ tipi: [String]) -> [Animale]`: crea gli animali (nomi `"A1"`, `"A2"`…, numerati solo quelli validi) saltando i tipi sconosciuti.', 'let z = creaTutti(["gatto", "pesce", "cane"])\neq("quanti", z.count, 2)\neq("secondo", z[1].presentati(), "A2 fa bau")', ['`if let a = try? crea(t, "A\\(r.count + 1)")`', 'Aggiungi solo quelli riusciti.']),
 ], 'protocol Animale {\n    var nome: String { get }\n    func verso() -> String\n}\n\nextension Animale {\n    func presentati() -> String { "\\(nome) fa \\(verso())" }\n}\n\nstruct Gatto: Animale {\n    let nome: String\n    func verso() -> String { "miao" }\n}\n\nstruct Cane: Animale {\n    let nome: String\n    func verso() -> String { "bau" }\n}\n\nenum ErroreZoo: Error {\n    case sconosciuto(String)\n}\n\nfunc crea(_ tipo: String, _ nome: String) throws -> Animale {\n    switch tipo {\n    case "gatto":\n        return Gatto(nome: nome)\n    case "cane":\n        return Cane(nome: nome)\n    default:\n        throw ErroreZoo.sconosciuto(tipo)\n    }\n}\n\nfunc creaTutti(_ tipi: [String]) -> [Animale] {\n    var r: [Animale] = []\n    for t in tipi {\n        if let a = try? crea(t, "A\\(r.count + 1)") {\n            r.append(a)\n        }\n    }\n    return r\n}\n',
   '// scrivi qui il protocollo, i tipi e le funzioni\n'))

# ------------------------------------------------------------ 10
sec('Swift moderno', 'opzionali, closure, map e filter, reduce e sorted, generics, Comparable', [
 L('01-opzionali', 'Opzionali: if let',
   """Un **opzionale** (`Int?`, `String?`) contiene un valore **oppure** `nil`. Per usarlo in sicurezza lo si "apre":

```swift
let n: Int? = Int("42")
if let valore = n {
    print(valore * 2)      // qui valore è un Int normale
} else {
    print("non c'è")
}
let x = n ?? 0             // valore di riserva
let l = nome?.count        // optional chaining: nil se nome è nil
```""",
   'let nome: String? = nil\nprint(nome?.count ?? 0)',
   'Scrivi `lunghezza(_ s: String?) -> Int` (0 se `nil`) e `primoPari(_ v: [Int]) -> Int?` (il primo pari, `nil` se non c\'è).',
   'func lunghezza(_ s: String?) -> Int {\n    return s?.count ?? 0\n}\n\nfunc primoPari(_ v: [Int]) -> Int? {\n    for x in v {\n        if x % 2 == 0 {\n            return x\n        }\n    }\n    return nil\n}\n',
   'eq("testo", lunghezza("pixel"), 5)\neq("nil", lunghezza(nil), 0)\neq("trovato", primoPari([3, 8, 4]), 8)\neq("nessuno", primoPari([1, 3]), nil)',
   ['`s?.count ?? 0`', 'Restituisci `nil` alla fine.'], start=stub([('lunghezza(_ s: String?) -> Int', '-1'), ('primoPari(_ v: [Int]) -> Int?', '0')])),
 L('02-closure', 'Closure',
   """Una **closure** è una funzione scritta al volo tra `{ }`. Il tipo di una funzione si scrive `(Int) -> Int`; `$0` è il primo argomento:

```swift
let doppio: (Int) -> Int = { x in x * 2 }
let triplo: (Int) -> Int = { $0 * 3 }
doppio(5)    // 10

func applica(_ n: Int, _ f: (Int) -> Int) -> Int { f(n) }
applica(4) { $0 + 1 }   // 5
```""",
   'let quadrato = { (x: Int) in x * x }\nprint(quadrato(9))',
   'Scrivi `moltiplicatore(_ k: Int) -> (Int) -> Int` che restituisce una closure, e `applicaNVolte(_ x: Int, _ n: Int, _ f: (Int) -> Int) -> Int` che applica `f` n volte.',
   'func moltiplicatore(_ k: Int) -> (Int) -> Int {\n    return { $0 * k }\n}\n\nfunc applicaNVolte(_ x: Int, _ n: Int, _ f: (Int) -> Int) -> Int {\n    var r = x\n    for _ in 0..<n {\n        r = f(r)\n    }\n    return r\n}\n',
   'eq("triplo", moltiplicatore(3)(5), 15)\neq("tre volte +2", applicaNVolte(1, 3) { $0 + 2 }, 7)\neq("raddoppi", applicaNVolte(1, 10, moltiplicatore(2)), 1024)',
   ['`return { $0 * k }`', '`for _ in 0..<n { r = f(r) }`'], start=SCRIVI),
 L('03-map-filter', 'map e filter',
   """Gli array hanno metodi che prendono una closure:

```swift
numeri.filter { $0 % 2 == 0 }    // tiene i pari
numeri.map { $0 * $0 }           // li trasforma
parole.contains { $0.count > 5 } // ce n'è almeno una?
numeri.compactMap { Int($0) }    // trasforma e scarta i nil
```""",
   'let v = [1, 2, 3, 4]\nprint(v.filter { $0 > 2 }.map { $0 * 10 })',
   'Completa `lunghezzeLunghe(_ parole: [String])` (le lunghezze delle parole con più di 3 lettere) e `numeriValidi(_ testi: [String])` (i testi convertibili in `Int`, con `compactMap`), senza cicli.',
   'func lunghezzeLunghe(_ parole: [String]) -> [Int] {\n    return parole.filter { $0.count > 3 }.map { $0.count }\n}\n\nfunc numeriValidi(_ testi: [String]) -> [Int] {\n    return testi.compactMap { Int($0) }\n}\n',
   'eq("lunghe", lunghezzeLunghe(["re", "drago", "elfo", "su"]), [5, 4])\neq("validi", numeriValidi(["3", "x", "-1", ""]), [3, -1])',
   ['`.filter { ... }.map { $0.count }`', '`testi.compactMap { Int($0) }`'], start=stub([('lunghezzeLunghe(_ parole: [String]) -> [Int]', '[]'), ('numeriValidi(_ testi: [String]) -> [Int]', '[]')])),
 L('04-reduce-sorted', 'reduce e sorted(by:)',
   """- `reduce` combina tutti gli elementi in un solo valore, partendo da un valore iniziale
- `sorted(by:)` ordina con una closure che dice se `a` viene prima di `b`

```swift
[1, 2, 3].reduce(0, +)                 // 6
[1, 2, 3].reduce(0) { $0 + $1 * $1 }   // 14
parole.sorted { $0.count < $1.count }
```""",
   'print([4, 5, 6].reduce(1, *))',
   'Completa `sommaQuadrati(_ v: [Int])` con `reduce` e `perLunghezza(_ v: [String])` (ordinate per lunghezza e, a parità, alfabetiche).',
   'func sommaQuadrati(_ v: [Int]) -> Int {\n    return v.reduce(0) { $0 + $1 * $1 }\n}\n\nfunc perLunghezza(_ v: [String]) -> [String] {\n    return v.sorted { $0.count != $1.count ? $0.count < $1.count : $0 < $1 }\n}\n',
   'eq("quadrati", sommaQuadrati([1, 2, 3]), 14)\neq("vuoto", sommaQuadrati([]), 0)\neq("ordinate", perLunghezza(["orco", "re", "elfo", "su"]), ["re", "su", "elfo", "orco"])',
   ['`v.reduce(0) { $0 + $1 * $1 }`', 'Se le lunghezze sono diverse confronta quelle, altrimenti `$0 < $1`.'], start=stub([('sommaQuadrati(_ v: [Int]) -> Int', '-1'), ('perLunghezza(_ v: [String]) -> [String]', 'v')])),
 L('05-generics', 'Generics',
   """I **generics** rendono una funzione o un tipo valido per qualsiasi tipo `T`. Si può chiedere che `T` rispetti un protocollo, ad esempio `Comparable` (si può confrontare con `<`):

```swift
func primo<T>(_ v: [T]) -> T? { v.first }

func massimo<T: Comparable>(_ a: T, _ b: T) -> T {
    a > b ? a : b
}
massimo(3, 9)        // 9
massimo("re", "elfo")  // "re"
```""",
   'struct Scatola<T> {\n    let contenuto: T\n}\nprint(Scatola(contenuto: 42).contenuto)',
   'Crea la struct generica `Pila<T>` con `mutating func metti(_ x: T)`, `mutating func togli() -> T?` (l\'ultimo messo, `nil` se vuota) e la proprietà calcolata `quanti`.',
   'struct Pila<T> {\n    private var dati: [T] = []\n\n    var quanti: Int { dati.count }\n\n    mutating func metti(_ x: T) {\n        dati.append(x)\n    }\n\n    mutating func togli() -> T? {\n        return dati.popLast()\n    }\n}\n',
   'var pila = Pila<Int>()\npila.metti(1)\npila.metti(2)\npila.metti(3)\neq("quanti", pila.quanti, 3)\neq("ultimo", pila.togli(), 3)\nvar ps = Pila<String>()\nps.metti("a")\neq("string", ps.togli(), "a")\neq("vuota", ps.togli(), nil)',
   ['`struct Pila<T> { private var dati: [T] = [] ... }`', '`dati.popLast()` toglie l\'ultimo o dà `nil`.'], start='struct Pila<T> {\n    // scrivi qui\n}\n'),
 L('06-comparable', 'Rendere confrontabile: Comparable',
   """Se un tuo tipo adotta `Comparable` (definendo `<`), puoi usarlo con `sorted()`, `max()` e `min()`. Adottando `Equatable` puoi usare `==` (Swift lo genera da solo per le struct):

```swift
struct Carta: Comparable {
    let valore: Int
    static func < (a: Carta, b: Carta) -> Bool {
        a.valore < b.valore
    }
}
[Carta(valore: 7), Carta(valore: 2)].max()
```""",
   'struct Punti: Comparable {\n    let n: Int\n    static func < (a: Punti, b: Punti) -> Bool { a.n < b.n }\n}\nprint([Punti(n: 3), Punti(n: 9)].max()!.n)',
   'Crea la struct `Giocatore: Comparable` con `nome` e `punti`, dove `<` mette prima chi ha **più** punti e, a parità, il nome in ordine alfabetico. Così `sorted()` darà la classifica.',
   'struct Giocatore: Comparable {\n    let nome: String\n    let punti: Int\n\n    static func < (a: Giocatore, b: Giocatore) -> Bool {\n        if a.punti != b.punti {\n            return a.punti > b.punti\n        }\n        return a.nome < b.nome\n    }\n}\n',
   'let cl = [Giocatore(nome: "Bob", punti: 5), Giocatore(nome: "Zoe", punti: 9), Giocatore(nome: "Ada", punti: 9)].sorted()\neq("classifica", cl.map { $0.nome }, ["Ada", "Zoe", "Bob"])\neq("uguali", Giocatore(nome: "a", punti: 1), Giocatore(nome: "a", punti: 1))',
   ['`static func < (a: Giocatore, b: Giocatore) -> Bool`', 'Più punti viene prima: `a.punti > b.punti`.'], start='// scrivi qui la struct Giocatore\n'),
], B('Boss: il Re di Swift', 'L\'ultimo boss usa tutto il linguaggio moderno.', [
   ('Crea la struct `Eroe` con `nome` e `punti`, e `classifica(_ v: [Eroe]) -> [String]`: i nomi per punti decrescenti (a parità, alfabetico).', 'eq("classifica", classifica([Eroe(nome: "Bob", punti: 5), Eroe(nome: "Zoe", punti: 9), Eroe(nome: "Ada", punti: 9)]), ["Ada", "Zoe", "Bob"])', ['`v.sorted { ... }.map { $0.nome }`', 'Confronta i punti, poi i nomi.']),
   ('Aggiungi `migliore(_ v: [Eroe]) -> Eroe?` e `media(_ v: [Eroe]) -> Double` (0 se vuoto).', 'eq("migliore", migliore([Eroe(nome: "Bob", punti: 5), Eroe(nome: "Ada", punti: 9)])?.nome, "Ada")\ncheck("vuoto", migliore([]) == nil, "con la lista vuota serve nil")\neq("media", media([Eroe(nome: "a", punti: 4), Eroe(nome: "b", punti: 6)]), 5.0)\neq("media vuota", media([]), 0.0)', ['`v.max { $0.punti < $1.punti }`', '`Double(v.reduce(0) { $0 + $1.punti }) / Double(v.count)`']),
   ('Aggiungi `promossi(_ v: [Eroe], soglia: Int) -> [String]`: i nomi di chi ha almeno la soglia, nell\'ordine originale.', 'eq("promossi", promossi([Eroe(nome: "Ada", punti: 9), Eroe(nome: "Bob", punti: 3), Eroe(nome: "Cid", punti: 6)], soglia: 6), ["Ada", "Cid"])', ['`.filter { $0.punti >= soglia }`', 'Poi `.map { $0.nome }`.']),
 ], 'struct Eroe {\n    let nome: String\n    let punti: Int\n}\n\nfunc classifica(_ v: [Eroe]) -> [String] {\n    return v.sorted { $0.punti != $1.punti ? $0.punti > $1.punti : $0.nome < $1.nome }.map { $0.nome }\n}\n\nfunc migliore(_ v: [Eroe]) -> Eroe? {\n    return v.max { $0.punti < $1.punti }\n}\n\nfunc media(_ v: [Eroe]) -> Double {\n    if v.isEmpty { return 0 }\n    return Double(v.reduce(0) { $0 + $1.punti }) / Double(v.count)\n}\n\nfunc promossi(_ v: [Eroe], soglia: Int) -> [String] {\n    return v.filter { $0.punti >= soglia }.map { $0.nome }\n}\n',
   '// scrivi qui la struct Eroe e le funzioni\n'))
