# Corso di Kotlin: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'kotlin'
S = []


def stub(sigs):
    """Codice iniziale: funzioni vuote (firma, valore restituito)."""
    return '\n\n'.join(f'fun {s} {{\n    // scrivi qui\n' + (f'    return {z}\n' if z else '') + '}' for s, z in sigs) + '\n'


COMMENT = 'fun main() {\n    // scrivi qui\n}'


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


def main(body):
    return 'fun main() {\n' + '\n'.join(('    ' + l) if l else '' for l in body.split('\n')) + '\n}\n'


SCRIVI = '// scrivi qui le funzioni\n'

# ------------------------------------------------------------ 1
sec('Primi passi', 'println, val e var, divisione, template di stringa, const', [
 O('01-println', 'Il primo programma',
   """Un programma Kotlin parte dalla funzione `main`. Per stampare una riga si usa `println`:

```kotlin
fun main() {
    println("Ciao!")
    println(3 * 7)
}
```

Niente `;` alla fine delle righe!""",
   'fun main() {\n    println("Benvenuto in PixelCode")\n}',
   'Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice, unendolo al testo con `+`).',
   main('println("Ciao, mondo!")\nprintln("Il risultato è " + 3 * 7)'),
   'Ciao, mondo!\nIl risultato è 21',
   ['`println("Il risultato è " + 3 * 7)`', 'Tutto va dentro `fun main() { ... }`.']),
 O('02-val-var', 'val e var',
   """- `val` crea una variabile che **non può cambiare** (preferiscila sempre)
- `var` crea una variabile che può cambiare

Kotlin deduce il tipo da solo, ma puoi anche scriverlo:

```kotlin
val nome = "Ada"
var vite: Int = 3
vite -= 1
```""",
   'var oro = 50\noro += 10\nprintln("Oro: " + oro)',
   'Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.',
   main('var monete = 20\nmonete += 15\nmonete *= 2\nprintln("Monete: " + monete)'),
   'Monete: 70',
   ['Serve `var`, perché cambia.', '`monete += 15` e `monete *= 2`.']),
 L('03-divisione', 'Divisione intera e decimali',
   """Tra due `Int`, `/` è una divisione **intera** e `%` dà il resto. Per i decimali serve un `Double`: si converte con `.toDouble()`.

Per farlo controllare dal gioco, scriverai delle **funzioni**:

```kotlin
fun media(a: Int, b: Int): Double {
    return (a + b).toDouble() / 2
}
```""",
   'println(17 / 5)     // 3\nprintln(17 % 5)     // 2\nprintln(17 / 5.0)   // 3.4',
   'Completa `minutiAvanzati(totale: Int)` (i minuti che restano tolte le ore piene) e `media(a: Int, b: Int)` (con la virgola).',
   'fun minutiAvanzati(totale: Int): Int {\n    return totale % 60\n}\n\nfun media(a: Int, b: Int): Double {\n    return (a + b).toDouble() / 2\n}\n',
   'eq("135 minuti", minutiAvanzati(135), 15)\neq("60 minuti", minutiAvanzati(60), 0)\neq("media 3 e 4", media(3, 4), 3.5)',
   ['`totale % 60`', '`(a + b).toDouble() / 2`'], start=stub([('minutiAvanzati(totale: Int): Int', '-1'), ('media(a: Int, b: Int): Double', '0.0')])),
 L('04-template', 'Testo: i template',
   """Nelle stringhe, `$nome` inserisce una variabile e `${...}` un'espressione. Per i decimali c'è `"%.2f".format(x)`:

```kotlin
val nome = "Ada"
val lv = 7
"$nome lv$lv"           // "Ada lv7"
"${nome.length} lettere"
"%.2f".format(2.5)      // "2.50"
```""",
   'val nome = "Luna"\nprintln("$nome ha ${nome.length} lettere")',
   'Completa `scheda(nome: String, livello: Int, oro: Double)` → ad esempio `"Luna lv4 - 12.50 oro"`.',
   'fun scheda(nome: String, livello: Int, oro: Double): String {\n    return "$nome lv$livello - ${"%.2f".format(java.util.Locale.ROOT, oro)} oro"\n}\n',
   'eq("Luna", scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro")\neq("Bob", scheda("Bob", 10, 3.0), "Bob lv10 - 3.00 oro")',
   ['`"$nome lv$livello - ${"%.2f".format(oro)} oro"`', 'Se esce la virgola al posto del punto, usa `"%.2f".format(java.util.Locale.ROOT, oro)`.'], start=stub([('scheda(nome: String, livello: Int, oro: Double): String', '""')])),
 L('05-const', 'Costanti: const val',
   """Le costanti fisse del programma si scrivono `const val`, fuori dalle funzioni, con il nome in MAIUSCOLO:

```kotlin
const val VITA_MASSIMA = 100
```""",
   'const val PI_GRECO = 3.14159\n\nfun main() {\n    println(2 * PI_GRECO)\n}',
   'Dichiara `const val SECONDI_ORA = 3600` e completa `secondi(ore: Int, minuti: Int)` usandola.',
   'const val SECONDI_ORA = 3600\n\nfun secondi(ore: Int, minuti: Int): Int {\n    return ore * SECONDI_ORA + minuti * 60\n}\n',
   'eq("costante", SECONDI_ORA, 3600)\neq("1h30", secondi(1, 30), 5400)\neq("0h1", secondi(0, 1), 60)',
   ['`const val SECONDI_ORA = 3600` fuori dalla funzione.', 'Un minuto sono 60 secondi.'], start=stub([('secondi(ore: Int, minuti: Int): Int', '0')])),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera; `print` non va a capo; nei template `$x` inserisce il valore.',
   'print("a")\nprintln("b")',
   main('val x = 7\nval y = 2\nprintln(x / y)\nprintln(x % y)\nprintln(x.toDouble() / y)\nprintln("$x + $y = ${x + y}")\nprintln(x > y)\nprint("A")\nprintln("B")'),
   ['`x.toDouble() / y` fa 3.5.', '`"$x + $y"` stampa i valori, `${x + y}` calcola.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Scrivi `totale(prezzo: Int, quantita: Int): Int`.', 'eq("totale", totale(12, 5), 60)', ['`return prezzo * quantita`', 'Oppure `= prezzo * quantita`.']),
   ('Aggiungi `scontato(prezzo: Int, sconto: Int): Double` (sconto in percentuale).', 'eq("20%", scontato(50, 20), 40.0)\neq("15%", scontato(10, 15), 8.5)', ['`prezzo * (100 - sconto) / 100.0`', '`100.0` dà la virgola.']),
   ('Aggiungi `scontrino(quantita: Int, prezzo: Int): String` → `"5 pozioni x 12 = 60"`.', 'eq("scontrino", scontrino(5, 12), "5 pozioni x 12 = 60")', ['Usa un template.', 'Riusa `totale`.']),
 ], 'fun totale(prezzo: Int, quantita: Int): Int {\n    return prezzo * quantita\n}\n\nfun scontato(prezzo: Int, sconto: Int): Double {\n    return prezzo * (100 - sconto) / 100.0\n}\n\nfun scontrino(quantita: Int, prezzo: Int): String {\n    return "$quantita pozioni x $prezzo = ${totale(prezzo, quantita)}"\n}\n', SCRIVI))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'Boolean, if come espressione, else if, && || !, when, when con intervalli', [
 L('01-boolean', 'Vero o falso: Boolean',
   """I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `Boolean`: `true` o `false`.

```kotlin
val vite = 0
val sconfitto = vite == 0   // true
```""",
   'println(5 > 3)',
   'Completa `sconfitto(vite: Int)`: vero se le vite sono 0 o meno.',
   'fun sconfitto(vite: Int): Boolean {\n    return vite <= 0\n}\n',
   'eq("0 vite", sconfitto(0), true)\neq("3 vite", sconfitto(3), false)\neq("-1", sconfitto(-1), true)',
   ['`return vite <= 0`', 'Il confronto è già un `Boolean`.'], start=stub([('sconfitto(vite: Int): Boolean', 'false')])),
 L('02-if', 'if è un\'espressione',
   """In Kotlin `if`/`else` **restituisce un valore**: non serve l'operatore ternario.

```kotlin
val esito = if (punti >= 100) "superato" else "riprova"
val max = if (a > b) a else b
```""",
   'val eta = 15\nprintln(if (eta >= 18) "maggiorenne" else "minorenne")',
   'Completa `segno(n: Int)`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`, con un `if` usato come espressione.',
   'fun segno(n: Int): String {\n    return if (n > 0) "positivo" else "non positivo"\n}\n',
   'eq("5", segno(5), "positivo")\neq("-2", segno(-2), "non positivo")\neq("0", segno(0), "non positivo")',
   ['`return if (n > 0) ... else ...`', 'La condizione è `n > 0`.'], start=stub([('segno(n: Int): String', '""')])),
 L('03-else-if', 'Più casi: else if',
   """```kotlin
if (voto >= 9) return "ottimo"
else if (voto >= 6) return "sufficiente"
return "insufficiente"
```""",
   'val t = 18\nif (t > 25) println("caldo")\nelse if (t > 15) println("mite")\nelse println("freddo")',
   'Completa `rango(punti: Int)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   'fun rango(punti: Int): String {\n    if (punti >= 90) return "oro"\n    else if (punti >= 70) return "argento"\n    else if (punti >= 50) return "bronzo"\n    return "nessuno"\n}\n',
   'eq("95", rango(95), "oro")\neq("70", rango(70), "argento")\neq("55", rango(55), "bronzo")\neq("10", rango(10), "nessuno")',
   ['Parti dalla soglia più alta.', 'L\'ultimo `return` copre il resto.'], start=stub([('rango(punti: Int): String', '""')])),
 L('04-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non):

```kotlin
if (eta >= 12 && biglietto) { ... }
if (!piove) { ... }
```""",
   'val pioggia = false\nprintln(!pioggia)',
   'Completa `puoEntrare(eta: Int, biglietto: Boolean)`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   'fun puoEntrare(eta: Int, biglietto: Boolean): Boolean {\n    return (eta >= 12 && biglietto) || eta >= 65\n}\n',
   'eq("ragazzo con biglietto", puoEntrare(14, true), true)\neq("ragazzo senza", puoEntrare(14, false), false)\neq("bambino", puoEntrare(8, true), false)\neq("anziano", puoEntrare(70, false), true)',
   ['Due casi uniti da `||`.', 'Restituisci direttamente l\'espressione.'], start=stub([('puoEntrare(eta: Int, biglietto: Boolean): Boolean', 'false')])),
 L('05-when', 'Scegliere tra tanti: when',
   """`when` confronta un valore con tanti casi e, come `if`, **restituisce un valore**. `else` copre il resto:

```kotlin
val tipo = when (giorno) {
    6, 7 -> "weekend"
    1 -> "lunedì"
    else -> "feriale"
}
```""",
   'val voto = 7\nprintln(when (voto) {\n    9, 10 -> "ottimo"\n    6, 7, 8 -> "buono"\n    else -> "da rifare"\n})',
   'Completa `valore(rarita: String)` con un `when`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.',
   'fun valore(rarita: String): Int {\n    return when (rarita) {\n        "comune" -> 1\n        "raro" -> 5\n        "epico", "leggendario" -> 20\n        else -> 0\n    }\n}\n',
   'eq("comune", valore("comune"), 1)\neq("raro", valore("raro"), 5)\neq("leggendario", valore("leggendario"), 20)\neq("altro", valore("boh"), 0)',
   ['`return when (rarita) { ... }`', 'Più valori nello stesso caso, separati da virgola.'], start=stub([('valore(rarita: String): Int', '-1')])),
 L('06-when-range', 'when con intervalli e condizioni',
   """Nei casi di `when` puoi usare gli **intervalli** con `in`, oppure scrivere `when` senza argomento e mettere condizioni:

```kotlin
when (eta) {
    in 0..12 -> "bambino"
    in 13..17 -> "ragazzo"
    else -> "adulto"
}

when {
    x < 0 -> "negativo"
    x % 2 == 0 -> "pari"
    else -> "dispari"
}
```""",
   'val ora = 14\nprintln(when (ora) {\n    in 6..11 -> "mattina"\n    in 12..17 -> "pomeriggio"\n    else -> "sera"\n})',
   'Completa `taglia(cm: Int)` con `when` e intervalli: fino a 140 → `"S"`, da 141 a 170 → `"M"`, da 171 a 190 → `"L"`, sopra → `"XL"`.',
   'fun taglia(cm: Int): String {\n    return when (cm) {\n        in 0..140 -> "S"\n        in 141..170 -> "M"\n        in 171..190 -> "L"\n        else -> "XL"\n    }\n}\n',
   'eq("130", taglia(130), "S")\neq("141", taglia(141), "M")\neq("190", taglia(190), "L")\neq("200", taglia(200), "XL")',
   ['`in 141..170 -> "M"`', 'L\'intervallo `a..b` include entrambi gli estremi.'], start=stub([('taglia(cm: Int): String', '""')])),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `pedaggio(eta: Int): Int` con un `when`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq("bambino", pedaggio(6), 0)\neq("adulto", pedaggio(30), 5)\neq("10 anni", pedaggio(10), 5)\neq("anziano", pedaggio(70), 2)', ['`when { eta < 10 -> 0 ... }`', 'Attenzione ai confini.']),
   ('Aggiungi `puoPassare(eta: Int, monete: Int): Boolean`.', 'eq("bastano", puoPassare(30, 5), true)\neq("non bastano", puoPassare(30, 4), false)', ['`monete >= pedaggio(eta)`', 'Riusa `pedaggio`.']),
   ('Aggiungi `messaggio(eta: Int, monete: Int): String`: `"Passa pure"` oppure `"Ti mancano N monete"`.', 'eq("passa", messaggio(30, 9), "Passa pure")\neq("mancano", messaggio(30, 2), "Ti mancano 3 monete")', ['Un `if` come espressione.', '`"Ti mancano ${pedaggio(eta) - monete} monete"`']),
 ], 'fun pedaggio(eta: Int): Int {\n    return when {\n        eta < 10 -> 0\n        eta >= 65 -> 2\n        else -> 5\n    }\n}\n\nfun puoPassare(eta: Int, monete: Int): Boolean {\n    return monete >= pedaggio(eta)\n}\n\nfun messaggio(eta: Int, monete: Int): String {\n    return if (puoPassare(eta, monete)) "Passa pure" else "Ti mancano ${pedaggio(eta) - monete} monete"\n}\n', SCRIVI))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for e intervalli, step e downTo, while, do-while, break e continue, repeat e annidati', [
 O('01-for', 'Il ciclo for',
   """`for` scorre un **intervallo**: `1..5` va da 1 a 5 inclusi.

```kotlin
for (i in 1..3) {
    println("giro $i")
}
```""",
   'for (i in 1..3) println(i * 10)',
   'Stampa i numeri da 1 a 5, uno per riga.',
   main('for (i in 1..5) {\n    println(i)\n}'),
   '1\n2\n3\n4\n5',
   ['`for (i in 1..5)`', '`println(i)`']),
 L('02-step', 'Passi e conto alla rovescia',
   """```kotlin
for (i in 0 until 10)       // da 0 a 9 (10 escluso)
for (i in 0..10 step 2)     // 0, 2, 4, ... 10
for (i in 5 downTo 1)       // 5, 4, 3, 2, 1
```

Un **accumulatore** raccoglie il risultato giro dopo giro.""",
   'var somma = 0\nfor (i in 1..10) somma += i\nprintln(somma)',
   'Completa `sommaPari(n: Int)`: la somma dei pari da 2 a n, usando `step`.',
   'fun sommaPari(n: Int): Int {\n    var totale = 0\n    for (i in 2..n step 2) totale += i\n    return totale\n}\n',
   'eq("fino a 10", sommaPari(10), 30)\neq("fino a 7", sommaPari(7), 12)\neq("fino a 1", sommaPari(1), 0)',
   ['`for (i in 2..n step 2)`', 'Parti da `var totale = 0`.'], start=stub([('sommaPari(n: Int): Int', '-1')])),
 L('03-while', 'Finché è vero: while',
   """```kotlin
var n = 1
while (n < 100) n *= 2
```""",
   'var vite = 3\nwhile (vite > 0) {\n    println(vite)\n    vite--\n}',
   'Completa `anniPerRaddoppio(soldiIniziali: Double)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?',
   'fun anniPerRaddoppio(soldiIniziali: Double): Int {\n    var soldi = soldiIniziali\n    var anni = 0\n    while (soldi < soldiIniziali * 2) {\n        soldi *= 1.1\n        anni++\n    }\n    return anni\n}\n',
   'eq("da 100", anniPerRaddoppio(100.0), 8)\neq("da 1", anniPerRaddoppio(1.0), 8)',
   ['I parametri sono `val`: copia in un `var soldi`.', '`while (soldi < soldiIniziali * 2)`'], start=stub([('anniPerRaddoppio(soldiIniziali: Double): Int', '0')])),
 L('04-do-while', 'Almeno una volta: do-while',
   """`do { ... } while (condizione)` esegue il blocco **almeno una volta**:

```kotlin
var n = 0
do {
    n++
} while (n < 3)
```""",
   'val x = 10\ndo {\n    println("eseguito")\n} while (x < 5)',
   'Completa `sommaCifre(numero: Int)` con un `do-while` (per 0 dà 0).',
   'fun sommaCifre(numero: Int): Int {\n    var n = numero\n    var s = 0\n    do {\n        s += n % 10\n        n /= 10\n    } while (n > 0)\n    return s\n}\n',
   'eq("2024", sommaCifre(2024), 8)\neq("999", sommaCifre(999), 27)\neq("0", sommaCifre(0), 0)',
   ['Copia il parametro in un `var n`.', '`s += n % 10` poi `n /= 10`.'], start=stub([('sommaCifre(numero: Int): Int', '-1')])),
 L('05-break-continue', 'break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro dopo""",
   'for (i in 1..10) {\n    if (i % 2 == 0) continue\n    if (i > 7) break\n    print("$i ")\n}',
   'Completa `primoDivisore(n: Int)`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.',
   'fun primoDivisore(n: Int): Int {\n    var d = 2\n    while (d < n) {\n        if (n % d == 0) break\n        d++\n    }\n    return d\n}\n',
   'eq("91", primoDivisore(91), 7)\neq("primo", primoDivisore(13), 13)\neq("pari", primoDivisore(100), 2)',
   ['Un `var d = 2` e un ciclo `while (d < n)`.', 'Appena `n % d == 0`, `break`.'], start=stub([('primoDivisore(n: Int): Int', '0')])),
 O('06-annidati', 'Cicli annidati',
   """Un ciclo dentro l'altro. Per ripetere qualcosa un certo numero di volte c'è anche `repeat`:

```kotlin
for (r in 1..2) {
    for (c in 1..3) print("${r * c} ")
    println()
}
repeat(3) { print("*") }
```""",
   'for (i in 1..3) println("*".repeat(i))',
   'Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati** (senza `"*".repeat`).',
   main('for (r in 4 downTo 1) {\n    for (c in 1..r) {\n        print("*")\n    }\n    println()\n}'),
   '****\n***\n**\n*',
   ['Il ciclo esterno: `for (r in 4 downTo 1)`.', 'Quello interno stampa `*` con `print` (senza a capo).']),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `fattoriale(n: Int): Long`.', 'eq("5!", fattoriale(5), 120L)\neq("0!", fattoriale(0), 1L)\neq("15!", fattoriale(15), 1307674368000L)', ['Accumulatore `var r = 1L`.', '`for (i in 2..n)`']),
   ('Aggiungi `scale(piani: Int): Int`: quante scale se ognuna sale 3 piani (con `while`).', 'eq("10 piani", scale(10), 4)\neq("9 piani", scale(9), 3)\neq("0", scale(0), 0)', ['Due contatori.', '`while (saliti < piani)`']),
   ('Aggiungi `primo(n: Int): Boolean`.', 'eq("2", primo(2), true)\neq("97", primo(97), true)\neq("91", primo(91), false)\neq("1", primo(1), false)', ['Minori di 2: falso.', 'Prova i divisori finché `d * d <= n`.']),
 ], 'fun fattoriale(n: Int): Long {\n    var r = 1L\n    for (i in 2..n) r *= i\n    return r\n}\n\nfun scale(piani: Int): Int {\n    var saliti = 0\n    var n = 0\n    while (saliti < piani) {\n        saliti += 3\n        n++\n    }\n    return n\n}\n\nfun primo(n: Int): Boolean {\n    if (n < 2) return false\n    var d = 2\n    while (d * d <= n) {\n        if (n % d == 0) return false\n        d++\n    }\n    return true\n}\n', SCRIVI))

# ------------------------------------------------------------ 4
sec('Funzioni', 'fun, corpo a espressione, parametri predefiniti e con nome, vararg, Pair, ricorsione', [
 L('01-fun', 'Scrivere una funzione',
   """Una funzione dichiara i parametri con il loro tipo e, dopo i `:`, il tipo del risultato:

```kotlin
fun area(base: Int, altezza: Int): Int {
    return base * altezza
}
```""",
   'fun saluta(nome: String): String {\n    return "Ciao, $nome!"\n}',
   'Scrivi `perimetro(base: Int, altezza: Int): Int`.',
   'fun perimetro(base: Int, altezza: Int): Int {\n    return 2 * (base + altezza)\n}\n',
   'eq("3x4", perimetro(3, 4), 14)\neq("1x1", perimetro(1, 1), 4)',
   ['`fun perimetro(base: Int, altezza: Int): Int { ... }`', '`return 2 * (base + altezza)`'], start=SCRIVI),
 L('02-espressione', 'Funzioni in una riga',
   """Se una funzione restituisce solo un'espressione, si può scrivere con `=` (e il tipo del risultato si può omettere):

```kotlin
fun doppio(n: Int) = n * 2
fun pari(n: Int) = n % 2 == 0
```""",
   'fun quadrato(x: Int) = x * x\n\nfun main() {\n    println(quadrato(9))\n}',
   'Scrivi **in una riga** (con `=`) `cubo(n: Int)`, `media(a: Double, b: Double)` e `iniziale(nome: String)` (la prima lettera, come `Char`).',
   'fun cubo(n: Int) = n * n * n\n\nfun media(a: Double, b: Double) = (a + b) / 2\n\nfun iniziale(nome: String) = nome[0]\n',
   "eq(\"cubo\", cubo(3), 27)\neq(\"media\", media(3.0, 4.0), 3.5)\neq(\"iniziale\", iniziale(\"Ada\"), 'A')",
   ['`fun cubo(n: Int) = n * n * n`', '`nome[0]` è la prima lettera.'], start=SCRIVI),
 L('03-predefiniti', 'Parametri predefiniti e con nome',
   """Un parametro può avere un **valore predefinito**. Chiamando, puoi indicare i parametri **per nome**, anche in ordine diverso:

```kotlin
fun saluta(nome: String, saluto: String = "Ciao") = "$saluto, $nome!"

saluta("Ada")                     // "Ciao, Ada!"
saluta("Ada", saluto = "Salve")   // "Salve, Ada!"
```""",
   'fun potenza(b: Int, e: Int = 2): Int {\n    var r = 1\n    repeat(e) { r *= b }\n    return r\n}',
   "Scrivi `barra(pieni: Int, totale: Int = 10, simbolo: Char = '#')`: `pieni` simboli seguiti da trattini fino a `totale` (`barra(3, 5)` → `\"###--\"`).",
   "fun barra(pieni: Int, totale: Int = 10, simbolo: Char = '#'): String {\n    return simbolo.toString().repeat(pieni) + \"-\".repeat(totale - pieni)\n}\n",
   "eq(\"predefiniti\", barra(3), \"###-------\")\neq(\"totale\", barra(3, 5), \"###--\")\neq(\"per nome\", barra(2, simbolo = '*', totale = 4), \"**--\")",
   ['`simbolo.toString().repeat(pieni)`', "I predefiniti: `totale: Int = 10`."], start=SCRIVI),
 L('04-vararg', 'Quanti argomenti vuoi: vararg',
   """Con `vararg` una funzione accetta **quanti argomenti vuoi**; dentro, sono un array:

```kotlin
fun somma(vararg numeri: Int): Int {
    var t = 0
    for (n in numeri) t += n
    return t
}
somma(1, 2, 3)   // 6
somma()          // 0
```""",
   'fun saluta(vararg nomi: String) {\n    for (n in nomi) println("Ciao $n")\n}',
   'Scrivi `massimo(primo: Int, vararg altri: Int): Int`.',
   'fun massimo(primo: Int, vararg altri: Int): Int {\n    var m = primo\n    for (n in altri) {\n        if (n > m) m = n\n    }\n    return m\n}\n',
   'eq("tre numeri", massimo(3, 9, 2), 9)\neq("uno solo", massimo(-4), -4)',
   ['Parti da `var m = primo`.', 'Scorri `altri` con un `for`.'], start=SCRIVI),
 L('05-pair', 'Due risultati: Pair',
   """Una funzione può restituire **due valori** con un `Pair`, creato con `to`. Chi la chiama li separa con la **destrutturazione**:

```kotlin
fun dividi(a: Int, b: Int): Pair<Int, Int> = (a / b) to (a % b)

val (q, r) = dividi(17, 5)   // q = 3, r = 2
```""",
   'val coppia = "Ada" to 9\nprintln(coppia.first + " " + coppia.second)',
   'Scrivi `minMax(v: List<Int>): Pair<Int, Int>` (il minimo e il massimo) **con un ciclo**.',
   'fun minMax(v: List<Int>): Pair<Int, Int> {\n    var min = v[0]\n    var max = v[0]\n    for (x in v) {\n        if (x < min) min = x\n        if (x > max) max = x\n    }\n    return min to max\n}\n',
   'val (a, b) = minMax(listOf(4, -2, 9, 3))\neq("min", a, -2)\neq("max", b, 9)\neq("uno solo", minMax(listOf(7)), 7 to 7)',
   ['Parti dal primo elemento per entrambi.', '`return min to max`'], start=stub([('minMax(v: List<Int>): Pair<Int, Int>', '0 to 0')])),
 L('06-ricorsione', 'Ricorsione',
   """Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un caso base:

```kotlin
fun fattoriale(n: Int): Int =
    if (n <= 1) 1 else n * fattoriale(n - 1)
```""",
   'fun somma(n: Int): Int = if (n == 0) 0 else n + somma(n - 1)',
   'Scrivi in modo ricorsivo `potenza(b: Int, e: Int): Int` e `fib(n: Int): Int`.',
   'fun potenza(b: Int, e: Int): Int {\n    if (e == 0) return 1\n    return b * potenza(b, e - 1)\n}\n\nfun fib(n: Int): Int {\n    if (n < 2) return n\n    return fib(n - 1) + fib(n - 2)\n}\n',
   'eq("2^10", potenza(2, 10), 1024)\neq("3^0", potenza(3, 0), 1)\neq("fib 10", fib(10), 55)\neq("fib 0", fib(0), 0)',
   ['`potenza`: caso base `e == 0`.', '`fib`: casi base `n < 2`.'], start=stub([('potenza(b: Int, e: Int): Int', '0'), ('fib(n: Int): Int', '-1')])),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni.', [
   ("Scrivi `converti(gradi: Double, verso: Char = 'F'): Double`: `'F'` da Celsius a Fahrenheit, `'C'` il contrario.", "eq(\"37\", converti(37.0), 98.6)\neq(\"212 F\", converti(212.0, 'C'), 100.0)", ['Un parametro predefinito.', 'Il contrario: `(gradi - 32) * 5 / 9`.']),
   ('Aggiungi `media(vararg valori: Double): Double` (0 se nessuno).', 'eq("tre", media(1.0, 2.0, 6.0), 3.0)\neq("nessuno", media(), 0.0)', ['`valori.isEmpty()`', 'Somma e dividi per `valori.size`.']),
   ('Aggiungi `mcd(a: Int, b: Int): Int` ricorsivo (Euclide).', 'eq("12 e 18", mcd(12, 18), 6)\neq("17 e 5", mcd(17, 5), 1)\neq("con 0", mcd(7, 0), 7)', ['Caso base `b == 0`.', '`mcd(b, a % b)`']),
 ], "fun converti(gradi: Double, verso: Char = 'F'): Double {\n    return if (verso == 'F') gradi * 9 / 5 + 32 else (gradi - 32) * 5 / 9\n}\n\nfun media(vararg valori: Double): Double {\n    if (valori.isEmpty()) return 0.0\n    var s = 0.0\n    for (v in valori) s += v\n    return s / valori.size\n}\n\nfun mcd(a: Int, b: Int): Int = if (b == 0) a else mcd(b, a % b)\n", SCRIVI))

# ------------------------------------------------------------ 5
sec('Stringhe', 'indici e substring, confronti, indexOf, buildString, split e joinToString, Char e numeri', [
 L('01-substring', 'Lettere e lunghezza',
   """```kotlin
val s = "pixel"
s.length            // 5
s[0]                // 'p' (un Char)
s.substring(1, 4)   // "ixe" (da 1 incluso a 4 escluso)
s.take(2)           // "pi"
s.takeLast(2)       // "el"
```""",
   'val n = "Leonardo"\nprintln("${n[0]} ${n.length}")',
   'Completa `codice(nome: String)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   'fun codice(nome: String): String {\n    return nome.take(3) + nome.takeLast(2)\n}\n',
   'eq("Leonardo", codice("Leonardo"), "Leodo")\neq("Pixel", codice("Pixel"), "Pixel")',
   ['`nome.take(3)`', '`nome.takeLast(2)`'], start=stub([('codice(nome: String): String', '""')])),
 L('02-confronti', 'Confrontare stringhe',
   """In Kotlin `==` tra stringhe confronta il **testo**. Per ignorare maiuscole e minuscole: `equals(altra, ignoreCase = true)`. `trim()` toglie gli spazi ai lati:

```kotlin
"ciao" == "ciao"                          // true
"Ciao".equals("CIAO", ignoreCase = true)  // true
"  re ".trim()                            // "re"
```""",
   'val s = "drago"\nprintln(s == "drago")',
   'Completa `stessaParola(a: String, b: String)`: vero se sono uguali ignorando maiuscole e spazi ai lati.',
   'fun stessaParola(a: String, b: String): Boolean {\n    return a.trim().equals(b.trim(), ignoreCase = true)\n}\n',
   'eq("maiuscole", stessaParola("Drago", "DRAGO"), true)\neq("spazi", stessaParola("  elfo ", "Elfo"), true)\neq("diverse", stessaParola("orco", "orchi"), false)',
   ['`a.trim()` toglie gli spazi.', '`equals(..., ignoreCase = true)`'], start=stub([('stessaParola(a: String, b: String): Boolean', 'a == b')])),
 L('03-indexof', 'Cercare: indexOf e contains',
   """```kotlin
"banana".indexOf("nan")      // 2
"banana".indexOf("x")        // -1 (non c'è)
"banana".indexOf("a", 2)     // 3 (cerca da 2 in poi)
"banana".contains("ana")     // true
"banana".replace("a", "o")   // "bonono"
```""",
   'val f = "il drago rosso"\nprintln("${f.contains("drago")} ${f.indexOf("rosso")}")',
   'Completa `conta(testo: String, parola: String)`: quante volte compare `parola` (anche sovrapposta), con `indexOf`.',
   'fun conta(testo: String, parola: String): Int {\n    var n = 0\n    var pos = testo.indexOf(parola)\n    while (pos != -1) {\n        n++\n        pos = testo.indexOf(parola, pos + 1)\n    }\n    return n\n}\n',
   'eq("an", conta("banana", "an"), 2)\neq("sovrapposte", conta("aaa", "aa"), 2)\neq("nessuna", conta("ciao", "x"), 0)',
   ['Un ciclo finché `indexOf` non dà -1.', 'Riparti da `pos + 1`.'], start=stub([('conta(testo: String, parola: String): Int', '-1')])),
 L('04-buildstring', 'Costruire testo: buildString',
   """Per costruire un testo pezzo per pezzo c'è `buildString`: dentro, `append` aggiunge:

```kotlin
val s = buildString {
    for (i in 1..3) append("ab")
    append('!')
}
// "ababab!"
```""",
   'val s = buildString {\n    append("pixel")\n    append(" code")\n}\nprintln(s.uppercase())',
   'Completa `quadrato(n: Int)`: n righe di n `#` separate da `"\\n"` (senza a capo finale), con `buildString`.',
   "fun quadrato(n: Int): String {\n    return buildString {\n        for (r in 0 until n) {\n            if (r > 0) append(\"\\n\")\n            for (c in 0 until n) append('#')\n        }\n    }\n}\n",
   'eq("2", quadrato(2), "##\\n##")\neq("3", quadrato(3), "###\\n###\\n###")\neq("0", quadrato(0), "")',
   ["`append('#')` in un ciclo annidato.", 'Aggiungi `"\\n"` solo tra le righe.'], start=stub([('quadrato(n: Int): String', '""')])),
 L('05-split', 'Spezzare e unire',
   """- `s.split(" ")` spezza in una lista; `split(Regex("\\\\s+"))` spezza su uno o più spazi
- `lista.joinToString("-")` unisce

```kotlin
val p = "a,b,c".split(",")
p.joinToString(" / ")   // "a / b / c"
```""",
   'val p = "rosso verde blu".split(" ")\nprintln("${p.size} ${p.joinToString("+")}")',
   'Completa `slug(titolo: String)`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).',
   'fun slug(titolo: String): String {\n    return titolo.trim().lowercase().split(Regex("\\\\s+")).joinToString("-")\n}\n',
   'eq("titolo", slug("  Il Drago  Rosso "), "il-drago-rosso")\neq("una parola", slug("Pixel"), "pixel")',
   ['Prima `trim()` e `lowercase()`.', '`split(Regex("\\\\s+"))` e poi `joinToString("-")`.'], start=stub([('slug(titolo: String): String', '""')])),
 L('06-char', 'Caratteri e numeri',
   """- `c.isDigit()`, `c.isLetter()`, `c.uppercaseChar()`
- `c.digitToInt()` → il valore di una cifra
- `"42".toInt()` → 42 (errore se non è un numero); `"ciao".toIntOrNull()` → `null`

```kotlin
for (c in "R2D2") {
    if (c.isDigit()) ...
}
```""",
   'val n = "12".toInt()\nprintln("${n * 2} ${\'x\'.isLetter()}")',
   'Completa `sommaCifre(s: String)`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4).',
   'fun sommaCifre(s: String): Int {\n    var t = 0\n    for (c in s) {\n        if (c.isDigit()) t += c.digitToInt()\n    }\n    return t\n}\n',
   'eq("R2-D2", sommaCifre("R2-D2"), 4)\neq("data", sommaCifre("3/12"), 6)\neq("nessuna", sommaCifre("ciao"), 0)',
   ['`for (c in s)`', '`if (c.isDigit()) t += c.digitToInt()`'], start=stub([('sommaCifre(s: String): Int', '-1')])),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `acronimo(frase: String): String`: le iniziali maiuscole.', 'eq("PNG", acronimo("portable network graphics"), "PNG")\neq("spazi", acronimo("  ciao  mondo "), "CM")', ['`frase.trim().split(Regex("\\\\s+"))`', '`buildString` con `p[0].uppercaseChar()`.']),
   ('Aggiungi `palindroma(s: String): Boolean` (ignora spazi e maiuscole).', 'eq("Anna", palindroma("Anna"), true)\neq("frase", palindroma("I topi non avevano nipoti"), true)\neq("no", palindroma("pixel"), false)', ['`s.replace(" ", "").lowercase()`', 'Confrontala con `p.reversed()`.']),
   ('Aggiungi `censura(frase: String, parola: String): String`: ogni occorrenza diventa tanti `*`.', 'eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***")\neq("niente", censura("tutto ok", "bug"), "tutto ok")', ['`"*".repeat(parola.length)`', '`frase.replace(parola, ...)`']),
 ], 'fun acronimo(frase: String): String {\n    return buildString {\n        for (p in frase.trim().split(Regex("\\\\s+"))) {\n            if (p.isNotEmpty()) append(p[0].uppercaseChar())\n        }\n    }\n}\n\nfun palindroma(s: String): Boolean {\n    val p = s.replace(" ", "").lowercase()\n    return p == p.reversed()\n}\n\nfun censura(frase: String, parola: String): String {\n    return frase.replace(parola, "*".repeat(parola.length))\n}\n', SCRIVI))

# ------------------------------------------------------------ 6
sec('Liste', 'listOf, scorrere con indici, mutableListOf, modificare, ordinare, cercare', [
 L('01-listof', 'Liste',
   """`listOf` crea una lista **di sola lettura**. Gli indici partono da 0:

```kotlin
val voti = listOf(7, 9, 6)
voti[0]          // 7
voti.size        // 3
voti.last()      // 6
voti.getOrNull(9)   // null invece di un errore
```""",
   'val n = listOf(4, 8, 15)\nprintln(n[1] + n[2])',
   'Completa `ultimo(v: List<Int>)`: l\'ultimo elemento, oppure -1 se la lista è vuota.',
   'fun ultimo(v: List<Int>): Int {\n    if (v.isEmpty()) return -1\n    return v[v.size - 1]\n}\n',
   'eq("tre", ultimo(listOf(4, 8, 15)), 15)\neq("vuota", ultimo(listOf()), -1)',
   ['`v.isEmpty()`', 'L\'ultimo è `v[v.size - 1]` (o `v.last()`).'], start=stub([('ultimo(v: List<Int>): Int', '0')])),
 L('02-scorrere', 'Scorrere una lista',
   """```kotlin
for (v in voti) println(v)
for (i in voti.indices) println("$i: ${voti[i]}")
for ((i, v) in voti.withIndex()) println("$i: $v")
```""",
   'val zaino = listOf("spada", "mappa")\nfor ((i, o) in zaino.withIndex()) println("${i + 1}. $o")',
   'Completa `posizioniPari(v: List<Int>)`: la somma degli elementi nelle posizioni pari (0, 2, 4…), usando `withIndex()`.',
   'fun posizioniPari(v: List<Int>): Int {\n    var s = 0\n    for ((i, x) in v.withIndex()) {\n        if (i % 2 == 0) s += x\n    }\n    return s\n}\n',
   'eq("cinque", posizioniPari(listOf(10, 1, 20, 2, 30)), 60)\neq("vuota", posizioniPari(listOf()), 0)',
   ['`for ((i, x) in v.withIndex())`', 'Somma solo se `i % 2 == 0`.'], start=stub([('posizioniPari(v: List<Int>): Int', '-1')])),
 L('03-mutable', 'Liste che crescono: mutableListOf',
   """Per aggiungere e togliere serve una lista **modificabile**:

```kotlin
val zaino = mutableListOf<String>()
zaino.add("spada")
zaino.add("mappa")
zaino.remove("mappa")
zaino.contains("spada")   // true (oppure: "spada" in zaino)
```

`val` vuol dire che la variabile non cambia, ma la lista dentro sì.""",
   'val n = mutableListOf(1, 2)\nn.add(3)\nprintln(n)',
   'Completa `pari(numeri: List<Int>)`: una nuova lista con i soli pari (con un ciclo e `add`).',
   'fun pari(numeri: List<Int>): List<Int> {\n    val r = mutableListOf<Int>()\n    for (n in numeri) {\n        if (n % 2 == 0) r.add(n)\n    }\n    return r\n}\n',
   'eq("pari", pari(listOf(1, 2, 3, 4, 6)), listOf(2, 4, 6))\neq("nessuno", pari(listOf(1, 3)), listOf<Int>())',
   ['`val r = mutableListOf<Int>()`', '`r.add(n)` se è pari.'], start=stub([('pari(numeri: List<Int>): List<Int>', 'numeri')])),
 L('04-modificare', 'Modificare una lista',
   """```kotlin
lista.add(0, x)       // inserisce in testa
lista.removeAt(0)     // toglie il primo e lo restituisce
lista[1] = y          // sostituisce
lista.indexOf(x)      // posizione o -1
```""",
   'val c = mutableListOf("Ada", "Bob")\nc.add(0, "Zoe")\nprintln(c)',
   'Completa `turno(coda: MutableList<String>, nuovo: String)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.',
   'fun turno(coda: MutableList<String>, nuovo: String): String {\n    coda.add(nuovo)\n    return coda.removeAt(0)\n}\n',
   'val c = mutableListOf("Ada", "Bob")\neq("esce il primo", turno(c, "Cid"), "Ada")\neq("coda", c, listOf("Bob", "Cid"))',
   ['`coda.add(nuovo)`', '`removeAt(0)` restituisce l\'elemento tolto.'], start=stub([('turno(coda: MutableList<String>, nuovo: String): String', '""')])),
 L('05-ordinare', 'Ordinare',
   """- `lista.sorted()` / `sortedDescending()` restituiscono una **nuova** lista ordinata
- `lista.sort()` ordina una lista modificabile sul posto
- `distinct()` toglie i doppioni""",
   'val v = listOf(5, 20, 3)\nprintln(v.sorted())\nprintln(v)',
   'Completa `podio(punteggi: List<Int>)`: i 3 punteggi più alti, dal più alto (la lista originale non cambia).',
   'fun podio(punteggi: List<Int>): List<Int> {\n    return punteggi.sortedDescending().take(3)\n}\n',
   'val p = listOf(40, 90, 10, 70, 85)\neq("podio", podio(p), listOf(90, 85, 70))\neq("originale", p, listOf(40, 90, 10, 70, 85))',
   ['`sortedDescending()`', 'Poi `.take(3)`.'], start=stub([('podio(punteggi: List<Int>): List<Int>', 'punteggi')])),
 L('06-cercare', 'Cercare: in, count, max',
   """```kotlin
"spada" in zaino          // true se c'è
voti.count { it > 5 }     // quanti sono maggiori di 5
voti.maxOrNull()          // il massimo (null se vuota)
voti.sum()
```

Le `{ ... }` sono una piccola funzione: `it` è l'elemento.""",
   'val v = listOf(3, 9, 2, 9)\nprintln("${v.count { it == 9 }} ${v.maxOrNull()} ${v.sum()}")',
   'Completa `ordinateUniche(parole: List<String>)`: una lista senza doppioni, in ordine alfabetico. Poi `conta(v: List<Int>, x: Int)` con `count`.',
   'fun ordinateUniche(parole: List<String>): List<String> {\n    return parole.distinct().sorted()\n}\n\nfun conta(v: List<Int>, x: Int): Int {\n    return v.count { it == x }\n}\n',
   'eq("uniche", ordinateUniche(listOf("mappa", "corda", "mappa", "arco")), listOf("arco", "corda", "mappa"))\neq("conta", conta(listOf(1, 3, 1, 1), 1), 3)',
   ['`distinct().sorted()`', '`v.count { it == x }`'], start=stub([('ordinateUniche(parole: List<String>): List<String>', 'parole'), ('conta(v: List<Int>, x: Int): Int', '-1')])),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Scrivi `media(v: List<Int>): Double` (0 se vuota).', 'eq("media", media(listOf(6, 7, 8, 10)), 7.75)\neq("vuota", media(listOf()), 0.0)', ['`v.isEmpty()`', '`v.sum().toDouble() / v.size`']),
   ('Aggiungi `aggiungiUnico(lista: MutableList<String>, oggetto: String): MutableList<String>`: aggiunge solo se manca e restituisce la lista.', 'eq("aggiunto", aggiungiUnico(mutableListOf("a"), "b"), listOf("a", "b"))\neq("doppione", aggiungiUnico(mutableListOf("a"), "a"), listOf("a"))', ['`if (oggetto !in lista)`', 'Poi `return lista`.']),
   ('Aggiungi `unisciOrdinate(a: List<Int>, b: List<Int>): List<Int>`: tutti gli elementi, ordinati.', 'eq("unite", unisciOrdinate(listOf(5, 1), listOf(3, 9)), listOf(1, 3, 5, 9))', ['`a + b` unisce due liste.', 'Poi `.sorted()`.']),
 ], 'fun media(v: List<Int>): Double {\n    if (v.isEmpty()) return 0.0\n    return v.sum().toDouble() / v.size\n}\n\nfun aggiungiUnico(lista: MutableList<String>, oggetto: String): MutableList<String> {\n    if (oggetto !in lista) lista.add(oggetto)\n    return lista\n}\n\nfun unisciOrdinate(a: List<Int>, b: List<Int>): List<Int> {\n    return (a + b).sorted()\n}\n', SCRIVI))

# ------------------------------------------------------------ 7
sec('Mappe e insiemi', 'mapOf e to, chiavi che mancano, contare, scorrere, Set', [
 L('01-mapof', 'Mappe',
   """Una mappa associa chiavi e valori; le coppie si scrivono con `to`:

```kotlin
val prezzi = mutableMapOf("spada" to 50, "arco" to 30)
prezzi["spada"]          // 50
prezzi["scudo"] = 40     // aggiunge
"arco" in prezzi         // true
prezzi.size
```""",
   'val capitali = mapOf("Italia" to "Roma")\nprintln(capitali["Italia"])',
   'Completa `drago()`: crea una mappa modificabile con `"vita"` → 100 e `"forza"` → 12, togli 30 alla vita, aggiungi `"livello"` → 5 e restituiscila.',
   'fun drago(): Map<String, Int> {\n    val d = mutableMapOf("vita" to 100, "forza" to 12)\n    d["vita"] = d.getValue("vita") - 30\n    d["livello"] = 5\n    return d\n}\n',
   'eq("drago", drago(), mapOf("vita" to 70, "forza" to 12, "livello" to 5))',
   ['`mutableMapOf("vita" to 100, ...)`', '`d["vita"] = d.getValue("vita") - 30`'], start=stub([('drago(): Map<String, Int>', 'mapOf()')])),
 L('02-null-map', 'Chiavi che mancano',
   """`mappa[chiave]` restituisce `null` se la chiave non c'è. L'operatore **Elvis** `?:` dà un valore di riserva:

```kotlin
prezzi["scudo"] ?: 0        // 0 se manca
prezzi.getOrDefault("scudo", 0)
```""",
   'val p = mapOf("mela" to 1)\nprintln(p["pera"] ?: -1)',
   'Completa `prezzo(listino: Map<String, Int>, oggetto: String)`: il prezzo oppure -1, con `?:`.',
   'fun prezzo(listino: Map<String, Int>, oggetto: String): Int {\n    return listino[oggetto] ?: -1\n}\n',
   'val l = mapOf("spada" to 50, "sasso" to 0)\neq("presente", prezzo(l, "spada"), 50)\neq("gratis", prezzo(l, "sasso"), 0)\neq("assente", prezzo(l, "arco"), -1)',
   ['`listino[oggetto] ?: -1`', 'Una sola riga!'], start=stub([('prezzo(listino: Map<String, Int>, oggetto: String): Int', '0')])),
 L('03-contare', 'Contare con una mappa',
   """```kotlin
val c = mutableMapOf<String, Int>()
for (p in parole) c[p] = (c[p] ?: 0) + 1
```""",
   'val c = mutableMapOf<Char, Int>()\nfor (l in "mamma") c[l] = (c[l] ?: 0) + 1\nprintln(c)',
   'Completa `contaParole(frase: String)`: parola (minuscola) → quante volte compare.',
   'fun contaParole(frase: String): Map<String, Int> {\n    val c = mutableMapOf<String, Int>()\n    for (p in frase.lowercase().trim().split(Regex("\\\\s+"))) {\n        c[p] = (c[p] ?: 0) + 1\n    }\n    return c\n}\n',
   'eq("conteggi", contaParole("Il gatto e il topo"), mapOf("il" to 2, "gatto" to 1, "e" to 1, "topo" to 1))',
   ['Spezza con `split(Regex("\\\\s+"))`.', '`c[p] = (c[p] ?: 0) + 1`'], start=stub([('contaParole(frase: String): Map<String, Int>', 'mapOf()')])),
 L('04-scorrere', 'Scorrere una mappa',
   """```kotlin
for ((nome, voto) in voti) println("$nome: $voto")
voti.toSortedMap()     // le stesse coppie, con le chiavi in ordine
voti.keys              // le chiavi
voti.values            // i valori
```""",
   'val m = mapOf("b" to 2, "a" to 1)\nfor ((k, v) in m.toSortedMap()) println("$k=$v")',
   'Completa `promossi(voti: Map<String, Int>)`: la lista dei nomi con voto almeno 6, in ordine alfabetico.',
   'fun promossi(voti: Map<String, Int>): List<String> {\n    val r = mutableListOf<String>()\n    for ((nome, voto) in voti.toSortedMap()) {\n        if (voto >= 6) r.add(nome)\n    }\n    return r\n}\n',
   'eq("promossi", promossi(mapOf("Zoe" to 7, "Bob" to 5, "Ada" to 6, "Cid" to 10)), listOf("Ada", "Cid", "Zoe"))',
   ['`for ((nome, voto) in voti.toSortedMap())`', 'Aggiungi a una lista modificabile.'], start=stub([('promossi(voti: Map<String, Int>): List<String>', 'listOf()')])),
 L('05-set', 'Insiemi: Set',
   """Un `Set` non ha doppioni:

```kotlin
val visti = mutableSetOf<String>()
visti.add("a")     // true
visti.add("a")     // false: c'era già
"a" in visti       // true
setOf(1, 2) intersect setOf(2, 3)   // [2]
```""",
   'val l = "mamma".toSet()\nprintln(l)',
   'Completa `primoRipetuto(v: List<String>): String?`: il primo elemento che compare per la seconda volta, oppure `null`.',
   'fun primoRipetuto(v: List<String>): String? {\n    val visti = mutableSetOf<String>()\n    for (x in v) {\n        if (!visti.add(x)) return x\n    }\n    return null\n}\n',
   'eq("ripetuto", primoRipetuto(listOf("a", "b", "c", "b", "a")), "b")\neq("nessuno", primoRipetuto(listOf("x", "y")), null)',
   ['`visti.add(x)` restituisce `false` se c\'era già!', '`String?` vuol dire che può essere `null`.'], start=stub([('primoRipetuto(v: List<String>): String?', '""')])),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in mappe.', [
   ('Scrivi `perIniziale(nomi: List<String>): Map<Char, List<String>>` (nell\'ordine originale) con un ciclo.', "val g = perIniziale(listOf(\"Ada\", \"Bob\", \"Alan\"))\neq(\"A\", g['A'], listOf(\"Ada\", \"Alan\"))\neq(\"B\", g['B'], listOf(\"Bob\"))", ['Una `mutableMapOf<Char, MutableList<String>>()`.', '`g.getOrPut(n[0]) { mutableListOf() }.add(n)`']),
   ('Aggiungi `piuFrequente(v: List<String>): String?` (a parità, il primo in ordine alfabetico).', 'eq("frequente", piuFrequente(listOf("b", "a", "b", "a", "c")), "a")', ['Conta, poi scorri `toSortedMap()`.', 'Aggiorna solo se il conteggio è strettamente maggiore.']),
   ('Aggiungi `mancanti(richiesti: List<String>, posseduti: List<String>): List<String>`: i richiesti non posseduti, ordinati e senza doppioni.', 'eq("mancanti", mancanti(listOf("mappa", "corda", "torcia", "mappa"), listOf("corda")), listOf("mappa", "torcia"))', ['`richiesti.toSet() - posseduti.toSet()`', 'Poi `.sorted()`.']),
 ], 'fun perIniziale(nomi: List<String>): Map<Char, List<String>> {\n    val g = mutableMapOf<Char, MutableList<String>>()\n    for (n in nomi) g.getOrPut(n[0]) { mutableListOf() }.add(n)\n    return g\n}\n\nfun piuFrequente(v: List<String>): String? {\n    val c = mutableMapOf<String, Int>()\n    for (x in v) c[x] = (c[x] ?: 0) + 1\n    var best: String? = null\n    var n = 0\n    for ((k, conta) in c.toSortedMap()) {\n        if (conta > n) {\n            best = k\n            n = conta\n        }\n    }\n    return best\n}\n\nfun mancanti(richiesti: List<String>, posseduti: List<String>): List<String> {\n    return (richiesti.toSet() - posseduti.toSet()).sorted()\n}\n', SCRIVI))

# ------------------------------------------------------------ 8
sec('Classi e oggetti', 'costruttore primario, metodi, private set e init, toString, data class, companion object', [
 L('01-classe', 'Classi e oggetti',
   """Una **classe** è uno stampo. In Kotlin le proprietà si dichiarano direttamente nel **costruttore primario**, tra parentesi; gli oggetti si creano **senza** `new`:

```kotlin
class Eroe(val nome: String, var vita: Int = 100)

val ada = Eroe("Ada")
ada.vita -= 10
```""",
   'class Punto(val x: Int, val y: Int)\n\nfun main() {\n    val p = Punto(3, 4)\n    println(p.x + p.y)\n}',
   'Crea la classe `Pozione` con `nome` (non modificabile), `potenza` (non modificabile) e `usata` (modificabile, predefinito `false`).',
   'class Pozione(val nome: String, val potenza: Int, var usata: Boolean = false)\n',
   'val p = Pozione("cura", 20)\neq("nome", p.nome, "cura")\neq("potenza", p.potenza, 20)\neq("non usata", p.usata, false)\np.usata = true\neq("usata", p.usata, true)',
   ['`class Pozione(val nome: String, ...)`', '`var usata: Boolean = false`'], start='// scrivi qui la classe Pozione\n'),
 L('02-metodi', 'Metodi degli oggetti',
   """Dentro le `{ }` della classe si scrivono le funzioni dell'oggetto (**metodi**), che usano le sue proprietà:

```kotlin
class Rettangolo(val base: Int, val altezza: Int) {
    fun area() = base * altezza
}
Rettangolo(3, 4).area()   // 12
```""",
   'class Contatore {\n    var n = 0\n    fun incrementa() { n++ }\n}',
   'Crea la classe `Rettangolo(base, altezza)` con i metodi `area()`, `perimetro()` e `quadrato()`.',
   'class Rettangolo(val base: Int, val altezza: Int) {\n    fun area() = base * altezza\n\n    fun perimetro() = 2 * (base + altezza)\n\n    fun quadrato() = base == altezza\n}\n',
   'val r = Rettangolo(3, 4)\neq("area", r.area(), 12)\neq("perimetro", r.perimetro(), 14)\neq("non quadrato", r.quadrato(), false)\neq("quadrato", Rettangolo(2, 2).quadrato(), true)',
   ['I metodi vanno tra le `{ }` della classe.', 'Usano direttamente `base` e `altezza`.'], start='// scrivi qui la classe Rettangolo\n'),
 L('03-private-set', 'Proteggere i dati: private set e init',
   """Con `private set` una proprietà si legge da fuori ma si cambia solo dentro la classe. Il blocco `init` viene eseguito alla creazione; `require` lancia un errore se una condizione è falsa:

```kotlin
class Conto(saldoIniziale: Int) {
    var saldo = saldoIniziale
        private set

    init {
        require(saldoIniziale >= 0) { "saldo negativo" }
    }
}
```""",
   'class Moneta(val valore: Int) {\n    init { require(valore > 0) }\n}',
   'Crea la classe `Eroe(val nome: String)` con `vita` (parte da 100, `private set`) e i metodi `colpito(danno: Int)` (minimo 0) e `cura(n: Int)` (massimo 100).',
   'class Eroe(val nome: String) {\n    var vita = 100\n        private set\n\n    fun colpito(danno: Int) {\n        vita = maxOf(vita - danno, 0)\n    }\n\n    fun cura(n: Int) {\n        vita = minOf(vita + n, 100)\n    }\n}\n',
   'val e = Eroe("Ada")\ne.colpito(30)\neq("colpo", e.vita, 70)\ne.cura(50)\neq("massimo 100", e.vita, 100)\ne.colpito(500)\neq("minimo 0", e.vita, 0)',
   ['`var vita = 100` e sotto, indentato, `private set`.', '`maxOf` e `minOf` tengono i limiti.'], start='class Eroe(val nome: String) {\n    // scrivi qui\n}\n'),
 L('04-tostring', 'Descrivere un oggetto: toString',
   """`toString()` dice come trasformare l'oggetto in testo: lo usano `println` e i template. Si scrive con `override` perché **ridefinisce** un metodo che tutti gli oggetti hanno.

```kotlin
override fun toString() = "$nome ($vita PV)"
```""",
   'class Oro(val n: Int) {\n    override fun toString() = "$n oro"\n}',
   'Crea la classe `Mostro(nome, livello)` con `toString()` che restituisce ad esempio `Slime (lv 3)`.',
   'class Mostro(val nome: String, val livello: Int) {\n    override fun toString() = "$nome (lv $livello)"\n}\n',
   'eq("toString", Mostro("Slime", 3).toString(), "Slime (lv 3)")\neq("template", "${Mostro("Topo", 1)}", "Topo (lv 1)")',
   ['`override fun toString() = ...`', 'Usa un template.'], start='// scrivi qui la classe Mostro\n'),
 L('05-data', 'Classi di dati: data class',
   """Una `data class` genera da sola `toString`, `equals` (confronto per valore) e `copy`:

```kotlin
data class Punto(val x: Int, val y: Int)

Punto(3, 4) == Punto(3, 4)    // true
Punto(3, 4).copy(x = 9)       // Punto(x=9, y=4)
val (x, y) = Punto(3, 4)      // destrutturazione
```""",
   'data class Gemma(val colore: String, val valore: Int)\n\nfun main() {\n    println(Gemma("rubino", 50))\n}',
   'Crea la `data class Oggetto(nome: String, prezzo: Int, quantita: Int)` con il metodo `totale()`.',
   'data class Oggetto(val nome: String, val prezzo: Int, val quantita: Int) {\n    fun totale() = prezzo * quantita\n}\n',
   'val o = Oggetto("pozione", 5, 3)\neq("totale", o.totale(), 15)\neq("uguaglianza", o, Oggetto("pozione", 5, 3))\neq("copy", o.copy(quantita = 10).totale(), 50)\neq("toString", o.toString(), "Oggetto(nome=pozione, prezzo=5, quantita=3)")',
   ['`data class Oggetto(val nome: String, ...)`', 'Il metodo va tra le `{ }`.'], start='// scrivi qui la data class Oggetto\n'),
 L('06-companion', 'Membri della classe: companion object',
   """Kotlin non ha `static`: ciò che appartiene alla **classe** (e non al singolo oggetto) va in un `companion object`. Si usa con `NomeClasse.membro`:

```kotlin
class Mostro {
    companion object {
        var creati = 0
    }
    init { creati++ }
}
```""",
   'class Punti {\n    companion object {\n        const val MASSIMO = 999\n    }\n}',
   'Crea la classe `Biglietto` con un `companion object` che contiene `var prossimo = 100`, e la proprietà `val numero` che a ogni nuovo biglietto vale il numero successivo (100, 101, 102…).',
   'class Biglietto {\n    val numero = prossimo++\n\n    companion object {\n        var prossimo = 100\n    }\n}\n',
   'val a = Biglietto()\nval b = Biglietto()\nval c = Biglietto()\neq("primo", a.numero, 100)\neq("terzo", c.numero, 102)\neq("prossimo", Biglietto.prossimo, 103)',
   ['`companion object { var prossimo = 100 }`', '`val numero = prossimo++`'], start='class Biglietto {\n    // scrivi qui\n}\n'),
], B('Boss: l\'arena degli oggetti', 'Nell\'arena combattono oggetti.', [
   ('Crea la classe `Combattente(val nome: String, vita: Int, val forza: Int)` con la proprietà `vita` (`private set`), e i metodi `vivo()` e `subisci(d: Int)` (vita minima 0).', 'val c = Combattente("A", 30, 10)\nc.subisci(12)\neq("vita", c.vita, 18)\nc.subisci(100)\neq("minimo 0", c.vita, 0)\neq("sconfitto", c.vivo(), false)', ['`var vita = vita` dentro la classe, con `private set`.', '`vita = maxOf(vita - d, 0)`']),
   ('Aggiungi `colpisci(altro: Combattente)` e `toString()` → `"A: 30 PV"`.', 'val a = Combattente("A", 30, 10)\nval b = Combattente("B", 15, 4)\na.colpisci(b)\neq("colpo", b.vita, 5)\neq("toString", a.toString(), "A: 30 PV")', ['`altro.subisci(forza)`', '`override fun toString()`']),
   ('Scrivi la funzione `duello(a: Combattente, b: Combattente): String`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", duello(Combattente("Ada", 20, 8), Combattente("Bob", 30, 5)), "Ada")', ['`while (a.vivo() && b.vivo())`', 'b risponde solo se è vivo.']),
 ], 'class Combattente(val nome: String, vita: Int, val forza: Int) {\n    var vita = vita\n        private set\n\n    fun vivo() = vita > 0\n\n    fun subisci(d: Int) {\n        vita = maxOf(vita - d, 0)\n    }\n\n    fun colpisci(altro: Combattente) {\n        altro.subisci(forza)\n    }\n\n    override fun toString() = "$nome: $vita PV"\n}\n\nfun duello(a: Combattente, b: Combattente): String {\n    while (a.vivo() && b.vivo()) {\n        a.colpisci(b)\n        if (b.vivo()) b.colpisci(a)\n    }\n    return if (a.vivo()) a.nome else b.nome\n}\n',
   '// scrivi qui la classe Combattente e la funzione duello\n'))

# ------------------------------------------------------------ 9
sec('Ereditarietà ed eccezioni', 'open e override, abstract, interface, sealed e when, try come espressione, eccezioni tue', [
 L('01-open', 'Ereditarietà: open',
   """In Kotlin le classi sono **chiuse**: per poterle estendere vanno dichiarate `open`, e così i metodi da ridefinire. La figlia indica la madre dopo i `:` e le passa i parametri:

```kotlin
open class Personaggio(val nome: String) {
    fun saluta() = "Ciao, sono $nome"
    open fun attacco() = 1
}

class Mago(nome: String) : Personaggio(nome) {
    override fun attacco() = 5
}
```""",
   'open class Animale {\n    open fun verso() = "..."\n}\n\nclass Gatto : Animale() {\n    override fun verso() = "miao"\n}',
   'Data la classe `Personaggio`, crea `Mago` con la proprietà `mana` (parte da 50), il metodo `incanta(costo: Int): Boolean` e `attacco()` che vale 5.',
   'open class Personaggio(val nome: String) {\n    fun saluta() = "Ciao, sono $nome"\n    open fun attacco() = 1\n}\n\nclass Mago(nome: String) : Personaggio(nome) {\n    var mana = 50\n\n    fun incanta(costo: Int): Boolean {\n        if (costo > mana) return false\n        mana -= costo\n        return true\n    }\n\n    override fun attacco() = 5\n}\n',
   'val m = Mago("Merlo")\neq("saluta ereditato", m.saluta(), "Ciao, sono Merlo")\neq("incanta", m.incanta(20), true)\neq("mana", m.mana, 30)\neq("non basta", m.incanta(40), false)\nval p: Personaggio = m\neq("attacco", p.attacco(), 5)',
   ['`class Mago(nome: String) : Personaggio(nome)`', '`override fun attacco() = 5`'],
   start='open class Personaggio(val nome: String) {\n    fun saluta() = "Ciao, sono $nome"\n    open fun attacco() = 1\n}\n\n// scrivi qui la classe Mago\n'),
 L('02-abstract', 'Classi astratte',
   """Una classe `abstract` non si può creare direttamente; i suoi membri `abstract` non hanno corpo e le figlie **devono** scriverli:

```kotlin
abstract class Forma {
    abstract fun area(): Double
    fun descrivi() = "area ${area()}"
}
class Quadrato(val lato: Double) : Forma() {
    override fun area() = lato * lato
}
```""",
   'abstract class Suono {\n    abstract fun emetti(): String\n}',
   'Data la classe astratta `Forma`, crea `Cerchio(r)` (area `3.14 * r * r`) e `Rett(b, h)` e la funzione `areaTotale(forme: List<Forma>): Double`.',
   'abstract class Forma {\n    abstract fun area(): Double\n}\n\nclass Cerchio(val r: Double) : Forma() {\n    override fun area() = 3.14 * r * r\n}\n\nclass Rett(val b: Double, val h: Double) : Forma() {\n    override fun area() = b * h\n}\n\nfun areaTotale(forme: List<Forma>): Double {\n    var t = 0.0\n    for (f in forme) t += f.area()\n    return t\n}\n',
   'eq("cerchio", Cerchio(10.0).area(), 314.0)\neq("totale", areaTotale(listOf(Cerchio(10.0), Rett(2.0, 3.0))), 320.0)\neq("vuoto", areaTotale(listOf()), 0.0)',
   ['Ogni figlia: `override fun area() = ...`', 'La figlia scrive `: Forma()`.'],
   start='abstract class Forma {\n    abstract fun area(): Double\n}\n\n// scrivi qui Cerchio, Rett e areaTotale\n'),
 L('03-interface', 'Interfacce',
   """Un'**interfaccia** elenca dei membri che una classe promette di avere. Una classe può implementarne **più** di una (senza parentesi dopo il nome):

```kotlin
interface Volante {
    fun vola(): String
}
class Drago : Volante {
    override fun vola() = "il drago vola"
}
```""",
   'interface Saluto {\n    fun ciao(): String\n}\n\nclass Gatto : Saluto {\n    override fun ciao() = "miao"\n}',
   'Crea l\'interfaccia `Incantesimo` con `costo(): Int` e `nome(): String`, le classi `Fuoco` (costo 5, nome `"fuoco"`) e `Gelo` (costo 3, `"gelo"`), e la funzione `costoTotale(v: List<Incantesimo>): Int`.',
   'interface Incantesimo {\n    fun costo(): Int\n    fun nome(): String\n}\n\nclass Fuoco : Incantesimo {\n    override fun costo() = 5\n    override fun nome() = "fuoco"\n}\n\nclass Gelo : Incantesimo {\n    override fun costo() = 3\n    override fun nome() = "gelo"\n}\n\nfun costoTotale(v: List<Incantesimo>): Int {\n    var t = 0\n    for (i in v) t += i.costo()\n    return t\n}\n',
   'val i: Incantesimo = Fuoco()\neq("fuoco", i.costo(), 5)\neq("gelo nome", Gelo().nome(), "gelo")\neq("totale", costoTotale(listOf(Fuoco(), Gelo(), Gelo())), 11)',
   ['`class Fuoco : Incantesimo`', 'I metodi implementati usano `override`.'], start='// scrivi qui l\'interfaccia, le classi e costoTotale\n'),
 L('04-sealed', 'Gerarchie chiuse: sealed class',
   """Una `sealed class` ha un insieme **chiuso** di figlie. Con `when` + `is` il compilatore sa che hai coperto tutti i casi e non serve `else`:

```kotlin
sealed class Esito
class Vittoria(val punti: Int) : Esito()
class Sconfitta(val motivo: String) : Esito()

fun descrivi(e: Esito) = when (e) {
    is Vittoria -> "vinto con ${e.punti}"
    is Sconfitta -> "perso: ${e.motivo}"
}
```

Dopo `is`, Kotlin sa già il tipo (*smart cast*).""",
   'val x: Any = "ciao"\nif (x is String) println(x.length)',
   'Data la `sealed class Mossa` con `Attacco(danno)`, `Cura(punti)` e `Fuga`, scrivi `applica(vita: Int, m: Mossa): Int`: l\'attacco toglie il danno, la cura aggiunge i punti, la fuga lascia la vita com\'è.',
   'sealed class Mossa\nclass Attacco(val danno: Int) : Mossa()\nclass Cura(val punti: Int) : Mossa()\nclass Fuga : Mossa()\n\nfun applica(vita: Int, m: Mossa): Int = when (m) {\n    is Attacco -> vita - m.danno\n    is Cura -> vita + m.punti\n    is Fuga -> vita\n}\n',
   'eq("attacco", applica(50, Attacco(12)), 38)\neq("cura", applica(50, Cura(5)), 55)\neq("fuga", applica(50, Fuga()), 50)',
   ['`when (m) { is Attacco -> ... }`', 'Dentro il caso, `m.danno` funziona da solo.'],
   start='sealed class Mossa\nclass Attacco(val danno: Int) : Mossa()\nclass Cura(val punti: Int) : Mossa()\nclass Fuga : Mossa()\n\n// scrivi qui la funzione applica\n'),
 L('05-try', 'Gestire gli errori: try',
   """Quando qualcosa va storto Kotlin **lancia un'eccezione**. Con `try`/`catch` la si cattura. Anche `try` è un'**espressione**:

```kotlin
val n = try {
    "ciao".toInt()
} catch (e: NumberFormatException) {
    0
}
```""",
   'try {\n    val v = listOf(1, 2)\n    println(v[5])\n} catch (e: IndexOutOfBoundsException) {\n    println("fuori dalla lista")\n}',
   'Completa `numeroOZero(testo: String)`: il numero, oppure 0 se il testo non è valido, usando `try`/`catch` e `toInt()`.',
   'fun numeroOZero(testo: String): Int {\n    return try {\n        testo.trim().toInt()\n    } catch (e: NumberFormatException) {\n        0\n    }\n}\n',
   'eq("valido", numeroOZero("42"), 42)\neq("spazi", numeroOZero(" 7 "), 7)\neq("non valido", numeroOZero("abc"), 0)',
   ['`toInt()` lancia `NumberFormatException`.', '`return try { ... } catch (e: NumberFormatException) { 0 }`'], start=stub([('numeroOZero(testo: String): Int', 'testo.toInt()')])),
 L('06-throw', 'Lanciare le tue eccezioni',
   """Con `throw` si lancia un'eccezione. Le tue eccezioni sono classi che estendono `Exception`:

```kotlin
class ManaFinito(msg: String) : Exception(msg)

if (costo > mana) throw ManaFinito("mana insufficiente")
```""",
   'try {\n    throw IllegalArgumentException("età negativa")\n} catch (e: IllegalArgumentException) {\n    println(e.message)\n}',
   'Crea l\'eccezione `SaldoInsufficiente(msg: String)` e la funzione `preleva(saldo: Int, importo: Int): Int`: il nuovo saldo, oppure lancia `SaldoInsufficiente("saldo insufficiente")`.',
   'class SaldoInsufficiente(msg: String) : Exception(msg)\n\nfun preleva(saldo: Int, importo: Int): Int {\n    if (importo > saldo) throw SaldoInsufficiente("saldo insufficiente")\n    return saldo - importo\n}\n',
   'eq("prelievo", preleva(100, 30), 70)\nval msg = try {\n    preleva(10, 50)\n    null\n} catch (e: SaldoInsufficiente) {\n    e.message\n}\neq("errore", msg, "saldo insufficiente")',
   ['`class SaldoInsufficiente(msg: String) : Exception(msg)`', '`throw SaldoInsufficiente("saldo insufficiente")`'], start='// scrivi qui l\'eccezione e la funzione preleva\n'),
], B('Boss: lo zoo polimorfico', 'Nello zoo ogni animale fa a modo suo.', [
   ('Crea la classe astratta `Animale(val nome: String)` con `abstract fun verso(): String` e `fun presentati()` → `"NOME fa VERSO"`, e le figlie `Gatto` (`"miao"`) e `Cane` (`"bau"`).', 'eq("gatto", Gatto("Micio").presentati(), "Micio fa miao")\nval a: Animale = Cane("Fido")\neq("cane", a.verso(), "bau")', ['`class Gatto(nome: String) : Animale(nome)`', '`presentati` usa `verso()`.']),
   ('Crea l\'eccezione `AnimaleSconosciuto(msg: String)` e la funzione `crea(tipo: String, nome: String): Animale`: `"gatto"` o `"cane"`, altrimenti lancia `AnimaleSconosciuto`.', 'eq("crea", crea("gatto", "Tom").presentati(), "Tom fa miao")\nval preso = try {\n    crea("pesce", "Nemo")\n    false\n} catch (e: AnimaleSconosciuto) {\n    true\n}\ncheck("sconosciuto", preso, "per un tipo sconosciuto serve AnimaleSconosciuto")', ['Un `when` con `else -> throw AnimaleSconosciuto(tipo)`.', '`: Exception(msg)`']),
   ('Aggiungi `creaTutti(tipi: List<String>): List<Animale>`: crea gli animali (nomi `"A1"`, `"A2"`…, numerati solo quelli validi) saltando i tipi sconosciuti.', 'val z = creaTutti(listOf("gatto", "pesce", "cane"))\neq("quanti", z.size, 2)\neq("secondo", z[1].presentati(), "A2 fa bau")', ['Un `try`/`catch` dentro il ciclo.', 'Il nome usa `r.size + 1`.']),
 ], 'abstract class Animale(val nome: String) {\n    abstract fun verso(): String\n    fun presentati() = "$nome fa ${verso()}"\n}\n\nclass Gatto(nome: String) : Animale(nome) {\n    override fun verso() = "miao"\n}\n\nclass Cane(nome: String) : Animale(nome) {\n    override fun verso() = "bau"\n}\n\nclass AnimaleSconosciuto(msg: String) : Exception(msg)\n\nfun crea(tipo: String, nome: String): Animale = when (tipo) {\n    "gatto" -> Gatto(nome)\n    "cane" -> Cane(nome)\n    else -> throw AnimaleSconosciuto(tipo)\n}\n\nfun creaTutti(tipi: List<String>): List<Animale> {\n    val r = mutableListOf<Animale>()\n    for (t in tipi) {\n        try {\n            r.add(crea(t, "A${r.size + 1}"))\n        } catch (e: AnimaleSconosciuto) {\n            // saltato\n        }\n    }\n    return r\n}\n',
   '// scrivi qui le classi e le funzioni\n'))

# ------------------------------------------------------------ 10
sec('Kotlin moderno', 'null safety, lambda, filter e map, sortedBy e groupBy, funzioni di estensione, enum class', [
 L('01-null', 'Sicuri contro null',
   """In Kotlin una variabile può essere `null` **solo** se il tipo ha il `?`. Per usarla in sicurezza:

```kotlin
val nome: String? = null
nome?.length          // null invece di un errore
nome?.length ?: 0     // 0: il valore di riserva (Elvis)
if (nome != null) println(nome.length)   // qui è sicuro
"42".toIntOrNull()    // 42;  "ciao".toIntOrNull() → null
```""",
   'val s: String? = null\nprintln(s?.length ?: -1)',
   'Completa `lunghezza(s: String?)`: la lunghezza oppure 0, e `somma(testi: List<String>)`: la somma dei testi che sono numeri validi, ignorando gli altri (usa `toIntOrNull()`).',
   'fun lunghezza(s: String?): Int {\n    return s?.length ?: 0\n}\n\nfun somma(testi: List<String>): Int {\n    var t = 0\n    for (x in testi) t += x.toIntOrNull() ?: 0\n    return t\n}\n',
   'eq("testo", lunghezza("pixel"), 5)\neq("null", lunghezza(null), 0)\neq("somma", somma(listOf("3", "ciao", "4", "")), 7)',
   ['`s?.length ?: 0`', '`x.toIntOrNull() ?: 0`'], start=stub([('lunghezza(s: String?): Int', '-1'), ('somma(testi: List<String>): Int', '-1')])),
 L('02-lambda', 'Lambda',
   """Una **lambda** è una funzione scritta al volo tra `{ }`. Il tipo di una funzione si scrive `(Int) -> Int`. Se c'è un solo parametro si può chiamare `it`:

```kotlin
val doppio: (Int) -> Int = { x -> x * 2 }
val triplo: (Int) -> Int = { it * 3 }
doppio(5)    // 10

fun applica(n: Int, f: (Int) -> Int) = f(n)
applica(4) { it + 1 }   // 5
```""",
   'val quadrato = { x: Int -> x * x }\nprintln(quadrato(9))',
   'Scrivi `moltiplicatore(k: Int): (Int) -> Int` che restituisce una lambda, e `applicaNVolte(x: Int, n: Int, f: (Int) -> Int): Int` che applica `f` n volte.',
   'fun moltiplicatore(k: Int): (Int) -> Int {\n    return { it * k }\n}\n\nfun applicaNVolte(x: Int, n: Int, f: (Int) -> Int): Int {\n    var r = x\n    repeat(n) { r = f(r) }\n    return r\n}\n',
   'eq("triplo", moltiplicatore(3)(5), 15)\neq("tre volte +2", applicaNVolte(1, 3) { it + 2 }, 7)\neq("raddoppi", applicaNVolte(1, 10, moltiplicatore(2)), 1024)',
   ['`return { it * k }`', '`repeat(n) { r = f(r) }`'], start=SCRIVI),
 L('03-filter-map', 'filter e map',
   """Le liste hanno funzioni che prendono una lambda:

```kotlin
numeri.filter { it % 2 == 0 }    // tiene i pari
numeri.map { it * it }           // li trasforma
numeri.sumOf { it * 2 }
parole.any { it.length > 5 }     // ce n'è almeno una?
parole.all { it.isNotEmpty() }   // lo sono tutte?
```""",
   'val v = listOf(1, 2, 3, 4)\nprintln(v.filter { it > 2 }.map { it * 10 })',
   'Completa `lunghezzeLunghe(parole: List<String>)` (le lunghezze delle parole con più di 3 lettere) e `sommaQuadrati(v: List<Int>)`, senza cicli.',
   'fun lunghezzeLunghe(parole: List<String>): List<Int> {\n    return parole.filter { it.length > 3 }.map { it.length }\n}\n\nfun sommaQuadrati(v: List<Int>): Int {\n    return v.sumOf { it * it }\n}\n',
   'eq("lunghe", lunghezzeLunghe(listOf("re", "drago", "elfo", "su")), listOf(5, 4))\neq("quadrati", sommaQuadrati(listOf(1, 2, 3)), 14)\neq("vuota", sommaQuadrati(listOf()), 0)',
   ['`.filter { ... }.map { it.length }`', '`v.sumOf { it * it }`'], start=stub([('lunghezzeLunghe(parole: List<String>): List<Int>', 'listOf()'), ('sommaQuadrati(v: List<Int>): Int', '-1')])),
 L('04-sortedby', 'Ordinare e raggruppare',
   """```kotlin
parole.sortedBy { it.length }
giocatori.sortedWith(compareByDescending<G> { it.punti }.thenBy { it.nome })
parole.groupBy { it[0] }          // Map<Char, List<String>>
voti.maxByOrNull { it.value }
```""",
   'val g = listOf("Ada", "Bob", "Alan").groupBy { it[0] }\nprintln(g)',
   'Completa `perLunghezza(v: List<String>)` (ordinate per lunghezza e, a parità, alfabetiche) e `perIniziale(nomi: List<String>)` con `groupBy`.',
   'fun perLunghezza(v: List<String>): List<String> {\n    return v.sortedWith(compareBy<String> { it.length }.thenBy { it })\n}\n\nfun perIniziale(nomi: List<String>): Map<Char, List<String>> {\n    return nomi.groupBy { it[0] }\n}\n',
   'eq("ordinate", perLunghezza(listOf("orco", "re", "elfo", "su")), listOf("re", "su", "elfo", "orco"))\nval g = perIniziale(listOf("Ada", "Bob", "Alan"))\neq("A", g[\'A\'], listOf("Ada", "Alan"))\neq("B", g[\'B\'], listOf("Bob"))',
   ['`sortedWith(compareBy<String> { it.length }.thenBy { it })`', '`nomi.groupBy { it[0] }`'], start=stub([('perLunghezza(v: List<String>): List<String>', 'v'), ('perIniziale(nomi: List<String>): Map<Char, List<String>>', 'mapOf()')])),
 L('05-estensioni', 'Funzioni di estensione',
   """Puoi **aggiungere** funzioni a tipi che esistono già, anche `String` o `Int`! Dentro, `this` è il valore su cui la chiami:

```kotlin
fun String.urla() = this.uppercase() + "!"
fun Int.pari() = this % 2 == 0

"ciao".urla()   // "CIAO!"
4.pari()        // true
```""",
   'fun Int.quadrato() = this * this\n\nfun main() {\n    println(7.quadrato())\n}',
   'Scrivi le estensioni `String.vocali(): Int` (quante vocali a, e, i, o, u, ignorando le maiuscole) e `List<Int>.secondoMassimo(): Int` (il secondo valore più grande).',
   'fun String.vocali(): Int {\n    return this.lowercase().count { it in "aeiou" }\n}\n\nfun List<Int>.secondoMassimo(): Int {\n    return this.sortedDescending()[1]\n}\n',
   'eq("vocali", "PixelCode".vocali(), 4)\neq("nessuna", "xyz".vocali(), 0)\neq("secondo", listOf(4, 9, 7, 1).secondoMassimo(), 7)',
   ['`fun String.vocali(): Int { ... }`', '`count { it in "aeiou" }`'], start=SCRIVI),
 L('06-enum', 'Costanti con nome: enum class',
   """Una `enum class` ha un numero fisso di valori. Può avere proprietà e metodi; `entries` li elenca e `ordinal` dà la posizione:

```kotlin
enum class Direzione { NORD, EST, SUD, OVEST }

val d = Direzione.EST
Direzione.entries[(d.ordinal + 1) % 4]   // SUD
```""",
   'enum class Semaforo { ROSSO, GIALLO, VERDE }\n\nfun main() {\n    println(Semaforo.VERDE.ordinal)\n}',
   'Crea `enum class Direzione { NORD, EST, SUD, OVEST }` con i metodi `destra()` e `opposta()`.',
   'enum class Direzione {\n    NORD, EST, SUD, OVEST;\n\n    fun destra() = entries[(ordinal + 1) % 4]\n\n    fun opposta() = entries[(ordinal + 2) % 4]\n}\n',
   'eq("nord → est", Direzione.NORD.destra(), Direzione.EST)\neq("ovest → nord", Direzione.OVEST.destra(), Direzione.NORD)\neq("opposta", Direzione.EST.opposta(), Direzione.OVEST)',
   ['Dopo l\'elenco dei valori serve un `;` prima dei metodi.', '`entries[(ordinal + 1) % 4]`'], start='enum class Direzione {\n    NORD, EST, SUD, OVEST;\n\n    // scrivi qui i metodi\n}\n'),
], B('Boss: il Re di Kotlin', 'L\'ultimo boss usa tutto il linguaggio moderno.', [
   ('Crea la `data class Giocatore(val nome: String, val punti: Int)` e la funzione `classifica(v: List<Giocatore>): List<String>`: i nomi per punti decrescenti (a parità, alfabetico).', 'eq("classifica", classifica(listOf(Giocatore("Bob", 5), Giocatore("Zoe", 9), Giocatore("Ada", 9))), listOf("Ada", "Zoe", "Bob"))', ['`sortedWith(compareByDescending<Giocatore> { it.punti }.thenBy { it.nome })`', 'Poi `.map { it.nome }`.']),
   ('Aggiungi `migliore(v: List<Giocatore>): Giocatore?` e `media(v: List<Giocatore>): Double` (0 se vuota).', 'eq("migliore", migliore(listOf(Giocatore("Bob", 5), Giocatore("Ada", 9)))?.nome, "Ada")\neq("vuoto", migliore(listOf()), null)\neq("media", media(listOf(Giocatore("a", 4), Giocatore("b", 6))), 5.0)\neq("media vuota", media(listOf()), 0.0)', ['`v.maxByOrNull { it.punti }`', '`if (v.isEmpty()) 0.0 else v.map { it.punti }.average()`']),
   ('Aggiungi `promossi(v: List<Giocatore>, soglia: Int): Pair<List<String>, List<String>>`: con `partition`, i nomi di chi ha almeno la soglia e quelli degli altri.', 'val (si, no) = promossi(listOf(Giocatore("Ada", 9), Giocatore("Bob", 3), Giocatore("Cid", 6)), 6)\neq("promossi", si, listOf("Ada", "Cid"))\neq("bocciati", no, listOf("Bob"))', ['`val (a, b) = v.partition { it.punti >= soglia }`', 'Poi `a.map { it.nome } to b.map { it.nome }`.']),
 ], 'data class Giocatore(val nome: String, val punti: Int)\n\nfun classifica(v: List<Giocatore>): List<String> {\n    return v.sortedWith(compareByDescending<Giocatore> { it.punti }.thenBy { it.nome }).map { it.nome }\n}\n\nfun migliore(v: List<Giocatore>): Giocatore? = v.maxByOrNull { it.punti }\n\nfun media(v: List<Giocatore>): Double {\n    return if (v.isEmpty()) 0.0 else v.map { it.punti }.average()\n}\n\nfun promossi(v: List<Giocatore>, soglia: Int): Pair<List<String>, List<String>> {\n    val (a, b) = v.partition { it.punti >= soglia }\n    return a.map { it.nome } to b.map { it.nome }\n}\n',
   '// scrivi qui la data class Giocatore e le funzioni\n'))
