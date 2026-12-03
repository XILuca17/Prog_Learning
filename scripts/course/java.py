# Corso di Java: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'java'
S = []


def ind(code, n=1):
    return '\n'.join(('    ' * n + l) if l else '' for l in code.split('\n'))


def main(body='// scrivi qui', imports=''):
    """Programma con una sola classe Main e il suo main."""
    return f'{imports}public class Main {{\n    public static void main(String[] args) {{\n{ind(body, 2)}\n    }}\n}}\n'


def cls(name, body, imports=''):
    """Una classe (non pubblica) con metodi static."""
    return f'{imports}class {name} {{\n{ind(body)}\n}}\n'


def stub(name, sigs, imports='', extra=''):
    """Codice iniziale: metodi static vuoti (firma, valore restituito)."""
    body = '\n\n'.join(f'static {s} {{\n    // scrivi qui\n' + (f'    return {z};\n' if z else '') + '}' for s, z in sigs)
    return (extra.strip('\n') + '\n\n' if extra else '') + cls(name, body, imports)


COMMENT = main().rstrip('\n')


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def P(id, title, expl, ex, code, hints):
    return dict(id=id, title=title, type='predict', expl=expl, ex=ex, code=code, hints=hints)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol, start):
    return dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol, start=start)


def out(s):
    return f'check("output", OUTPUT.equals("{s}"), "atteso:\\n{s}");'


UT = 'import java.util.*;\n\n'

# ------------------------------------------------------------ 1
sec('Primi passi', 'main e println, variabili e tipi, divisione e cast, String, final', [
 L('01-println', 'Il primo programma',
   """In Java tutto vive dentro una **classe**. Il programma parte dal metodo `main`; per stampare si usa `System.out.println`, che va a capo da solo:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Ciao!");
    }
}
```

Ogni istruzione finisce con `;`.""",
   'System.out.println("Benvenuto in PixelCode");\nSystem.out.println(3 * 7);',
   'Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice, unendolo al testo con `+`).',
   main('System.out.println("Ciao, mondo!");\nSystem.out.println("Il risultato è " + 3 * 7);'),
   out('Ciao, mondo!\\nIl risultato è 21\\n'),
   ['`System.out.println("Il risultato è " + 3 * 7);`', 'Il `+` tra testo e numero unisce.']),
 L('02-variabili', 'Variabili e tipi',
   """Ogni variabile ha un **tipo** dichiarato: `int` (interi), `double` (con la virgola), `boolean`, `char`, `String`. Con `var` Java lo deduce da solo.

```java
int vite = 3;
double prezzo = 2.5;
String nome = "Ada";
var oro = 50;        // int
vite -= 1;
```""",
   'int oro = 50;\noro += 10;\nSystem.out.println("Oro: " + oro);',
   'Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.',
   main('int monete = 20;\nmonete += 15;\nmonete *= 2;\nSystem.out.println("Monete: " + monete);'),
   out('Monete: 70\\n'),
   ['`int monete = 20;` poi `monete += 15;` e `monete *= 2;`', '`System.out.println("Monete: " + monete);`']),
 L('03-divisione', 'Divisione intera e cast',
   """Tra due `int`, `/` è una divisione **intera** e `%` dà il resto. Per i decimali serve un `double`: si converte con un **cast** `(double)`.

Un **metodo** `static` è una funzione della classe; si chiama con `NomeClasse.metodo(...)`:

```java
class Conti {
    static double media(int a, int b) {
        return (double) (a + b) / 2;
    }
}
Conti.media(3, 4)   // 3.5
```""",
   'System.out.println(17 / 5 + " " + 17 % 5 + " " + 17 / 5.0);',
   'Nella classe `Conti` completa `minutiAvanzati(int totale)` (i minuti che restano tolte le ore piene) e `media(int a, int b)` (con la virgola).',
   cls('Conti', 'static int minutiAvanzati(int totale) {\n    return totale % 60;\n}\n\nstatic double media(int a, int b) {\n    return (double) (a + b) / 2;\n}'),
   'eq("135 minuti", Conti.minutiAvanzati(135), 15);\neq("60 minuti", Conti.minutiAvanzati(60), 0);\neq("media 3 e 4", Conti.media(3, 4), 3.5);',
   ['`totale % 60`', '`(double) (a + b) / 2`'], start=stub('Conti', [('int minutiAvanzati(int totale)', '-1'), ('double media(int a, int b)', '0')])),
 L('04-string', 'Testo: String',
   """Le `String` si uniscono con `+` e hanno tanti metodi. `String.format` usa dei segnaposto come `%d` (intero), `%s` (testo) e `%.2f` (2 decimali):

```java
String s = "Pixel" + "Code";
s.length()                        // 9
s.toUpperCase()                   // "PIXELCODE"
String.format("%s lv%d", "Ada", 7)   // "Ada lv7"
```""",
   'String nome = "Luna";\nSystem.out.println(String.format("%s ha %.1f punti", nome, 9.25));',
   'Nella classe `Schede` completa `scheda(String nome, int livello, double oro)` → ad esempio `"Luna lv4 - 12.50 oro"`.',
   cls('Schede', 'static String scheda(String nome, int livello, double oro) {\n    return String.format("%s lv%d - %.2f oro", nome, livello, oro);\n}'),
   'eq("Luna", Schede.scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro");\neq("Bob", Schede.scheda("Bob", 10, 3), "Bob lv10 - 3.00 oro");',
   ['`String.format("%s lv%d - %.2f oro", nome, livello, oro)`', '`%.2f` dà sempre due decimali.'], start=stub('Schede', [('String scheda(String nome, int livello, double oro)', '""')])),
 L('05-final', 'Costanti: final',
   """Una variabile `final` non può più cambiare. Le costanti della classe si scrivono `static final`, con il nome in MAIUSCOLO:

```java
class Gioco {
    static final int VITA_MASSIMA = 100;
}
```""",
   'final double PI = 3.14159;\nSystem.out.println(2 * PI);',
   'Nella classe `Tempo` dichiara `static final int SECONDI_ORA = 3600;` e completa `secondi(int ore, int minuti)` usandola.',
   cls('Tempo', 'static final int SECONDI_ORA = 3600;\n\nstatic int secondi(int ore, int minuti) {\n    return ore * SECONDI_ORA + minuti * 60;\n}'),
   'eq("costante", Tempo.SECONDI_ORA, 3600);\neq("1h30", Tempo.secondi(1, 30), 5400);\neq("0h1", Tempo.secondi(0, 1), 60);',
   ['`static final int SECONDI_ORA = 3600;` dentro la classe.', 'Un minuto sono 60 secondi.'], start=stub('Tempo', [('int secondi(int ore, int minuti)', '0')])),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera; `print` non va a capo; `+` tra testo e numeri si legge **da sinistra**: `"a" + 1 + 2` è `"a12"`, ma `1 + 2 + "a"` è `"3a"`.',
   'System.out.print("a");\nSystem.out.println("b");',
   main('int x = 7, y = 2;\nSystem.out.println(x / y);\nSystem.out.println(x % y);\nSystem.out.println((double) x / y);\nSystem.out.println("r" + x + y);\nSystem.out.println(x + y + "r");\nSystem.out.print("A");\nSystem.out.println("B");'),
   ['`"r" + 7 + 2` diventa `"r72"`.', '`7 + 2 + "r"` diventa `"9r"`.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Nella classe `Negozio` scrivi `static int totale(int prezzo, int quantita)`.', 'eq("totale", Negozio.totale(12, 5), 60);', ['`return prezzo * quantita;`', 'Il metodo è `static`.']),
   ('Aggiungi `static double scontato(int prezzo, int sconto)` (sconto in percentuale).', 'eq("20%", Negozio.scontato(50, 20), 40.0);\neq("15%", Negozio.scontato(10, 15), 8.5);', ['`prezzo * (100 - sconto) / 100.0`', '`100.0` dà la virgola.']),
   ('Aggiungi `static String scontrino(int quantita, int prezzo)` → `"5 pozioni x 12 = 60"`.', 'eq("scontrino", Negozio.scontrino(5, 12), "5 pozioni x 12 = 60");', ['Unisci con `+` oppure `String.format`.', 'Riusa `totale`.']),
 ], cls('Negozio', 'static int totale(int prezzo, int quantita) {\n    return prezzo * quantita;\n}\n\nstatic double scontato(int prezzo, int sconto) {\n    return prezzo * (100 - sconto) / 100.0;\n}\n\nstatic String scontrino(int quantita, int prezzo) {\n    return quantita + " pozioni x " + prezzo + " = " + totale(prezzo, quantita);\n}'),
   cls('Negozio', '// scrivi qui i metodi static')))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'boolean, if, else if, && || !, ternario, switch', [
 L('01-boolean', 'Vero o falso: boolean',
   """I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `boolean`: `true` o `false`.

```java
int vite = 0;
boolean sconfitto = vite == 0;   // true
```""",
   'System.out.println(5 > 3);',
   'Nella classe `Regole` completa `sconfitto(int vite)`: vero se le vite sono 0 o meno.',
   cls('Regole', 'static boolean sconfitto(int vite) {\n    return vite <= 0;\n}'),
   'eq("0 vite", Regole.sconfitto(0), true);\neq("3 vite", Regole.sconfitto(3), false);\neq("-1", Regole.sconfitto(-1), true);',
   ['`return vite <= 0;`', 'Il confronto è già un `boolean`.'], start=stub('Regole', [('boolean sconfitto(int vite)', 'false')])),
 L('02-if', 'Se... altrimenti: if ed else',
   """```java
if (punti >= 100) {
    System.out.println("Superato!");
} else {
    System.out.println("Riprova");
}
```""",
   'int eta = 15;\nif (eta >= 18) System.out.println("maggiorenne");\nelse System.out.println("minorenne");',
   'Nella classe `Regole` completa `segno(int n)`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.',
   cls('Regole', 'static String segno(int n) {\n    if (n > 0) {\n        return "positivo";\n    } else {\n        return "non positivo";\n    }\n}'),
   'eq("5", Regole.segno(5), "positivo");\neq("-2", Regole.segno(-2), "non positivo");\neq("0", Regole.segno(0), "non positivo");',
   ['La condizione è `n > 0`.', 'Un `return` per ramo.'], start=stub('Regole', [('String segno(int n)', '""')])),
 L('03-else-if', 'Più casi: else if',
   """```java
if (voto >= 9) return "ottimo";
else if (voto >= 6) return "sufficiente";
return "insufficiente";
```""",
   'int t = 18;\nif (t > 25) System.out.println("caldo");\nelse if (t > 15) System.out.println("mite");\nelse System.out.println("freddo");',
   'Nella classe `Regole` completa `rango(int punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   cls('Regole', 'static String rango(int punti) {\n    if (punti >= 90) return "oro";\n    else if (punti >= 70) return "argento";\n    else if (punti >= 50) return "bronzo";\n    return "nessuno";\n}'),
   'eq("95", Regole.rango(95), "oro");\neq("70", Regole.rango(70), "argento");\neq("55", Regole.rango(55), "bronzo");\neq("10", Regole.rango(10), "nessuno");',
   ['Parti dalla soglia più alta.', 'L\'ultimo `return` copre il resto.'], start=stub('Regole', [('String rango(int punti)', '""')])),
 L('04-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non):

```java
if (eta >= 12 && biglietto) { ... }
if (!piove) { ... }
```""",
   'boolean pioggia = false;\nSystem.out.println(!pioggia);',
   'Nella classe `Regole` completa `puoEntrare(int eta, boolean biglietto)`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   cls('Regole', 'static boolean puoEntrare(int eta, boolean biglietto) {\n    return (eta >= 12 && biglietto) || eta >= 65;\n}'),
   'eq("ragazzo con biglietto", Regole.puoEntrare(14, true), true);\neq("ragazzo senza", Regole.puoEntrare(14, false), false);\neq("bambino", Regole.puoEntrare(8, true), false);\neq("anziano", Regole.puoEntrare(70, false), true);',
   ['Due casi uniti da `||`.', 'Restituisci direttamente l\'espressione.'], start=stub('Regole', [('boolean puoEntrare(int eta, boolean biglietto)', 'false')])),
 L('05-ternario', 'L\'operatore ternario',
   """`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`:

```java
int max = a > b ? a : b;
String s = n % 2 == 0 ? "pari" : "dispari";
```""",
   'int n = 7;\nSystem.out.println(n % 2 == 0 ? "pari" : "dispari");',
   'Nella classe `Regole` completa `massimo3(int a, int b, int c)` con l\'operatore ternario.',
   cls('Regole', 'static int massimo3(int a, int b, int c) {\n    int m = a > b ? a : b;\n    return m > c ? m : c;\n}'),
   'eq("in mezzo", Regole.massimo3(3, 9, 4), 9);\neq("ultimo", Regole.massimo3(1, 2, 3), 3);\neq("primo", Regole.massimo3(5, 5, -1), 5);',
   ['Prima il massimo tra `a` e `b`.', 'Poi confrontalo con `c`.'], start=stub('Regole', [('int massimo3(int a, int b, int c)', '0')])),
 L('06-switch', 'Scegliere tra tanti: switch',
   """Lo `switch` moderno usa le frecce `->` e può **restituire un valore**. Niente `break` da ricordare:

```java
String tipo = switch (giorno) {
    case 6, 7 -> "weekend";
    case 1 -> "lunedì";
    default -> "feriale";
};
```

Funziona anche con le `String`.""",
   'int voto = 7;\nString g = switch (voto) {\n    case 9, 10 -> "ottimo";\n    case 6, 7, 8 -> "buono";\n    default -> "da rifare";\n};\nSystem.out.println(g);',
   'Nella classe `Regole` completa `valore(String rarita)` con uno `switch`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.',
   cls('Regole', 'static int valore(String rarita) {\n    return switch (rarita) {\n        case "comune" -> 1;\n        case "raro" -> 5;\n        case "epico", "leggendario" -> 20;\n        default -> 0;\n    };\n}'),
   'eq("comune", Regole.valore("comune"), 1);\neq("raro", Regole.valore("raro"), 5);\neq("leggendario", Regole.valore("leggendario"), 20);\neq("altro", Regole.valore("boh"), 0);',
   ['`return switch (rarita) { ... };`', 'Più valori nello stesso `case`, separati da virgola.'], start=stub('Regole', [('int valore(String rarita)', '-1')])),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Nella classe `Ponte` scrivi `static int pedaggio(int eta)`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq("bambino", Ponte.pedaggio(6), 0);\neq("adulto", Ponte.pedaggio(30), 5);\neq("10 anni", Ponte.pedaggio(10), 5);\neq("anziano", Ponte.pedaggio(70), 2);', ['Una catena di `if` / `else if`.', 'Attenzione ai confini.']),
   ('Aggiungi `static boolean puoPassare(int eta, int monete)`.', 'eq("bastano", Ponte.puoPassare(30, 5), true);\neq("non bastano", Ponte.puoPassare(30, 4), false);', ['`return monete >= pedaggio(eta);`', 'Riusa `pedaggio`.']),
   ('Aggiungi `static String messaggio(int eta, int monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.', 'eq("passa", Ponte.messaggio(30, 9), "Passa pure");\neq("mancano", Ponte.messaggio(30, 2), "Ti mancano 3 monete");', ['Un ternario con `puoPassare`.', '`"Ti mancano " + (pedaggio(eta) - monete) + " monete"`']),
 ], cls('Ponte', 'static int pedaggio(int eta) {\n    if (eta < 10) return 0;\n    else if (eta >= 65) return 2;\n    return 5;\n}\n\nstatic boolean puoPassare(int eta, int monete) {\n    return monete >= pedaggio(eta);\n}\n\nstatic String messaggio(int eta, int monete) {\n    return puoPassare(eta, monete) ? "Passa pure" : "Ti mancano " + (pedaggio(eta) - monete) + " monete";\n}'),
   cls('Ponte', '// scrivi qui i metodi static')))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for, accumulatori, while, do-while, break e continue, annidati', [
 L('01-for', 'Il ciclo for',
   """```java
for (int i = 0; i < 3; i++) {
    System.out.println("giro " + i);
}
```""",
   'for (int i = 1; i <= 3; i++) System.out.println(i * 10);',
   'Nel `main`, stampa i numeri da 1 a 5, uno per riga.',
   main('for (int i = 1; i <= 5; i++) {\n    System.out.println(i);\n}'),
   out('1\\n2\\n3\\n4\\n5\\n'),
   ['`for (int i = 1; i <= 5; i++)`', '`System.out.println(i);`']),
 L('02-accumulatore', 'Accumulare un risultato',
   """```java
int totale = 0;
for (int i = 1; i <= 3; i++) totale += i;   // 6
```""",
   'long p = 1;\nfor (int i = 1; i <= 10; i++) p *= i;\nSystem.out.println(p);',
   'Nella classe `Cicli` completa `sommaPari(int n)`: la somma dei pari da 2 a n.',
   cls('Cicli', 'static int sommaPari(int n) {\n    int totale = 0;\n    for (int i = 2; i <= n; i += 2) totale += i;\n    return totale;\n}'),
   'eq("fino a 10", Cicli.sommaPari(10), 30);\neq("fino a 7", Cicli.sommaPari(7), 12);\neq("fino a 1", Cicli.sommaPari(1), 0);',
   ['Parti da `totale = 0` e da `i = 2`.', 'Il passo è `i += 2`.'], start=stub('Cicli', [('int sommaPari(int n)', '-1')])),
 L('03-while', 'Finché è vero: while',
   """```java
int n = 1;
while (n < 100) n *= 2;
```""",
   'int vite = 3;\nwhile (vite > 0) {\n    System.out.println(vite);\n    vite--;\n}',
   'Nella classe `Cicli` completa `anniPerRaddoppio(double soldi)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?',
   cls('Cicli', 'static int anniPerRaddoppio(double soldi) {\n    double obiettivo = soldi * 2;\n    int anni = 0;\n    while (soldi < obiettivo) {\n        soldi *= 1.1;\n        anni++;\n    }\n    return anni;\n}'),
   'eq("da 100", Cicli.anniPerRaddoppio(100), 8);\neq("da 1", Cicli.anniPerRaddoppio(1), 8);',
   ['Salva l\'obiettivo prima del ciclo.', '`while (soldi < obiettivo)`'], start=stub('Cicli', [('int anniPerRaddoppio(double soldi)', '0')])),
 L('04-do-while', 'Almeno una volta: do-while',
   """`do { ... } while (condizione);` esegue il blocco **almeno una volta**:

```java
int n = 0;
do {
    n++;
} while (n < 3);
```""",
   'int x = 10;\ndo {\n    System.out.println("eseguito");\n} while (x < 5);',
   'Nella classe `Cicli` completa `sommaCifre(int n)` con un `do-while` (per 0 dà 0).',
   cls('Cicli', 'static int sommaCifre(int n) {\n    int s = 0;\n    do {\n        s += n % 10;\n        n /= 10;\n    } while (n > 0);\n    return s;\n}'),
   'eq("2024", Cicli.sommaCifre(2024), 8);\neq("999", Cicli.sommaCifre(999), 27);\neq("0", Cicli.sommaCifre(0), 0);',
   ['`s += n % 10;` poi `n /= 10;`', 'Ricorda il `;` dopo il `while`.'], start=stub('Cicli', [('int sommaCifre(int n)', '-1')])),
 L('05-break-continue', 'break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro dopo""",
   'for (int i = 1; i <= 10; i++) {\n    if (i % 2 == 0) continue;\n    if (i > 7) break;\n    System.out.print(i + " ");\n}',
   'Nella classe `Cicli` completa `primoDivisore(int n)`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.',
   cls('Cicli', 'static int primoDivisore(int n) {\n    int d;\n    for (d = 2; d < n; d++) {\n        if (n % d == 0) break;\n    }\n    return d;\n}'),
   'eq("91", Cicli.primoDivisore(91), 7);\neq("primo", Cicli.primoDivisore(13), 13);\neq("pari", Cicli.primoDivisore(100), 2);',
   ['Dichiara `d` fuori dal `for`.', 'Appena `n % d == 0`, `break`.'], start=stub('Cicli', [('int primoDivisore(int n)', '0')])),
 L('06-annidati', 'Cicli annidati',
   """```java
for (int r = 1; r <= 2; r++) {
    for (int c = 1; c <= 3; c++) System.out.print(r * c + " ");
    System.out.println();
}
```""",
   'for (int i = 1; i <= 3; i++) System.out.println("*".repeat(i));',
   'Nel `main` stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati** (senza `repeat`).',
   main('for (int r = 4; r >= 1; r--) {\n    for (int c = 0; c < r; c++) {\n        System.out.print("*");\n    }\n    System.out.println();\n}'),
   out('****\\n***\\n**\\n*\\n'),
   ['Il ciclo esterno scende da 4 a 1.', 'Quello interno stampa `*` con `print` (senza a capo).']),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Nella classe `Torre` scrivi `static long fattoriale(int n)`.', 'eq("5!", Torre.fattoriale(5), 120L);\neq("0!", Torre.fattoriale(0), 1L);\neq("15!", Torre.fattoriale(15), 1307674368000L);', ['Accumulatore `long r = 1;`', '`for (int i = 2; i <= n; i++)`']),
   ('Aggiungi `static int scale(int piani)`: quante scale se ognuna sale 3 piani (con `while`).', 'eq("10 piani", Torre.scale(10), 4);\neq("9 piani", Torre.scale(9), 3);\neq("0", Torre.scale(0), 0);', ['Due contatori.', '`while (saliti < piani)`']),
   ('Aggiungi `static boolean primo(int n)`.', 'eq("2", Torre.primo(2), true);\neq("97", Torre.primo(97), true);\neq("91", Torre.primo(91), false);\neq("1", Torre.primo(1), false);', ['Minori di 2: falso.', 'Prova i divisori finché `d * d <= n`.']),
 ], cls('Torre', 'static long fattoriale(int n) {\n    long r = 1;\n    for (int i = 2; i <= n; i++) r *= i;\n    return r;\n}\n\nstatic int scale(int piani) {\n    int saliti = 0, n = 0;\n    while (saliti < piani) {\n        saliti += 3;\n        n++;\n    }\n    return n;\n}\n\nstatic boolean primo(int n) {\n    if (n < 2) return false;\n    for (int d = 2; d * d <= n; d++) {\n        if (n % d == 0) return false;\n    }\n    return true;\n}'),
   cls('Torre', '// scrivi qui i metodi static')))

# ------------------------------------------------------------ 4
sec('Metodi', 'metodi static, overloading, varargs, ricorsione, ambito', [
 L('01-metodi', 'Scrivere un metodo',
   """Un metodo dichiara il tipo del risultato (`void` se non restituisce niente), il nome e i parametri:

```java
static int area(int base, int altezza) {
    return base * altezza;
}
```

I parametri di tipo primitivo (`int`, `double`…) sono **copie**.""",
   'static int doppio(int n) { return n * 2; }',
   'Nella classe `Geo` scrivi `static int perimetro(int base, int altezza)`.',
   cls('Geo', 'static int perimetro(int base, int altezza) {\n    return 2 * (base + altezza);\n}'),
   'eq("3x4", Geo.perimetro(3, 4), 14);\neq("1x1", Geo.perimetro(1, 1), 4);',
   ['`static int perimetro(int base, int altezza) { ... }`', '`return 2 * (base + altezza);`'], start=cls('Geo', '// scrivi qui il metodo perimetro')),
 L('02-overloading', 'Stesso nome, parametri diversi',
   """Più metodi possono avere lo **stesso nome** se i parametri sono diversi (*overloading*): Java sceglie quello giusto.

```java
static int doppio(int x) { return x * 2; }
static String doppio(String s) { return s + s; }
```""",
   'static double area(double r) { return 3.14 * r * r; }\nstatic double area(double b, double h) { return b * h; }',
   'Nella classe `Descr` scrivi tre metodi `descrivi`: con un `int` → `"intero 5"`, con un `double` → `"decimale"`, con un `boolean` → `"vero"` o `"falso"`.',
   cls('Descr', 'static String descrivi(int n) {\n    return "intero " + n;\n}\n\nstatic String descrivi(double d) {\n    return "decimale";\n}\n\nstatic String descrivi(boolean b) {\n    return b ? "vero" : "falso";\n}'),
   'eq("int", Descr.descrivi(5), "intero 5");\neq("double", Descr.descrivi(2.5), "decimale");\neq("boolean", Descr.descrivi(true), "vero");\neq("falso", Descr.descrivi(false), "falso");',
   ['Tre metodi con lo stesso nome.', 'Il tipo del parametro li distingue.'], start=cls('Descr', '// scrivi qui i tre metodi descrivi')),
 L('03-varargs', 'Quanti argomenti vuoi: varargs',
   """Con `...` un metodo accetta **quanti argomenti vuoi** dello stesso tipo; dentro, sono un array:

```java
static int somma(int... numeri) {
    int t = 0;
    for (int n : numeri) t += n;
    return t;
}
somma(1, 2, 3);   // 6
somma();          // 0
```""",
   'static void saluta(String... nomi) {\n    for (String n : nomi) System.out.println("Ciao " + n);\n}',
   'Nella classe `Num` scrivi `static int massimo(int primo, int... altri)`.',
   cls('Num', 'static int massimo(int primo, int... altri) {\n    int m = primo;\n    for (int n : altri) {\n        if (n > m) m = n;\n    }\n    return m;\n}'),
   'eq("tre numeri", Num.massimo(3, 9, 2), 9);\neq("uno solo", Num.massimo(-4), -4);',
   ['`altri` è un `int[]`.', 'Parti da `m = primo`.'], start=cls('Num', '// scrivi qui il metodo massimo')),
 L('04-ricorsione', 'Ricorsione',
   """Un metodo **ricorsivo** chiama sé stesso su un problema più piccolo, fino a un caso base:

```java
static int fattoriale(int n) {
    if (n <= 1) return 1;
    return n * fattoriale(n - 1);
}
```""",
   'static int somma(int n) { return n == 0 ? 0 : n + somma(n - 1); }',
   'Nella classe `Ric` scrivi `static int potenza(int b, int e)` e `static int fib(int n)` in modo ricorsivo.',
   cls('Ric', 'static int potenza(int b, int e) {\n    if (e == 0) return 1;\n    return b * potenza(b, e - 1);\n}\n\nstatic int fib(int n) {\n    if (n < 2) return n;\n    return fib(n - 1) + fib(n - 2);\n}'),
   'eq("2^10", Ric.potenza(2, 10), 1024);\neq("3^0", Ric.potenza(3, 0), 1);\neq("fib 10", Ric.fib(10), 55);\neq("fib 0", Ric.fib(0), 0);',
   ['`potenza`: caso base `e == 0`.', '`fib`: casi base `n < 2`.'], start=stub('Ric', [('int potenza(int b, int e)', '0'), ('int fib(int n)', '-1')])),
 L('05-static', 'Variabili della classe',
   """Una variabile `static` dichiarata nella classe (fuori dai metodi) è **condivisa** e mantiene il valore tra una chiamata e l'altra:

```java
class Contatore {
    static int chiamate = 0;
    static void tocca() { chiamate++; }
}
```""",
   'class Punti {\n    static int totale = 0;\n    static void aggiungi(int n) { totale += n; }\n}',
   'Nella classe `Biglietteria` scrivi la variabile `static int prossimo = 100;` e il metodo `static int biglietto()` che restituisce 100, poi 101, 102…',
   cls('Biglietteria', 'static int prossimo = 100;\n\nstatic int biglietto() {\n    return prossimo++;\n}'),
   'int a = Biglietteria.biglietto();\nint b = Biglietteria.biglietto();\neq("primo", a, 100);\neq("secondo", b, 101);\neq("prossimo", Biglietteria.prossimo, 102);',
   ['`static int prossimo = 100;` fuori dai metodi.', '`return prossimo++;`'], start=stub('Biglietteria', [('int biglietto()', '0')])),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per metodi.', [
   ('Nella classe `Alchimia` scrivi `static double converti(double gradi)` (Celsius → Fahrenheit) e `static double converti(double gradi, char verso)` (`\'F\'` come prima, `\'C\'` il contrario).', "eq(\"37\", Alchimia.converti(37), 98.6);\neq(\"212 F\", Alchimia.converti(212, 'C'), 100.0);", ['La versione con un solo parametro può chiamare l\'altra.', 'Il contrario: `(gradi - 32) * 5 / 9`.']),
   ('Aggiungi `static double media(double... valori)` (0 se nessuno).', 'eq("tre", Alchimia.media(1, 2, 6), 3.0);\neq("nessuno", Alchimia.media(), 0.0);', ['`valori.length == 0`', 'Somma e dividi.']),
   ('Aggiungi `static int mcd(int a, int b)` ricorsivo (Euclide).', 'eq("12 e 18", Alchimia.mcd(12, 18), 6);\neq("17 e 5", Alchimia.mcd(17, 5), 1);\neq("con 0", Alchimia.mcd(7, 0), 7);', ['Caso base `b == 0`.', '`return mcd(b, a % b);`']),
 ], cls('Alchimia', "static double converti(double gradi) {\n    return converti(gradi, 'F');\n}\n\nstatic double converti(double gradi, char verso) {\n    if (verso == 'F') return gradi * 9 / 5 + 32;\n    return (gradi - 32) * 5 / 9;\n}\n\nstatic double media(double... valori) {\n    if (valori.length == 0) return 0;\n    double s = 0;\n    for (double v : valori) s += v;\n    return s / valori.length;\n}\n\nstatic int mcd(int a, int b) {\n    if (b == 0) return a;\n    return mcd(b, a % b);\n}"),
   cls('Alchimia', '// scrivi qui i metodi static')))

# ------------------------------------------------------------ 5
sec('Stringhe', 'charAt e length, substring e indexOf, equals, StringBuilder, split e join, Character', [
 L('01-charat', 'Lettere e lunghezza',
   """```java
String s = "pixel";
s.length()          // 5
s.charAt(0)         // 'p' (un char)
s.substring(1, 4)   // "ixe" (da 1 incluso a 4 escluso)
s.substring(3)      // "el"
```""",
   'String n = "Leonardo";\nSystem.out.println(n.charAt(0) + " " + n.length());',
   'Nella classe `Testi` completa `codice(String nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   cls('Testi', 'static String codice(String nome) {\n    return nome.substring(0, 3) + nome.substring(nome.length() - 2);\n}'),
   'eq("Leonardo", Testi.codice("Leonardo"), "Leodo");\neq("Pixel", Testi.codice("Pixel"), "Pixel");',
   ['Le prime 3: `nome.substring(0, 3)`.', 'Le ultime 2: `nome.substring(nome.length() - 2)`.'], start=stub('Testi', [('String codice(String nome)', '""')])),
 L('02-equals', 'Confrontare stringhe: equals',
   """**Attenzione**: con le stringhe `==` controlla se sono lo *stesso oggetto*, non se hanno lo stesso testo! Si usa sempre `equals` (o `equalsIgnoreCase` per ignorare le maiuscole).

```java
String a = "ciao";
String b = new String("ciao");
a == b             // false!
a.equals(b)        // true
"Ciao".equalsIgnoreCase("CIAO")   // true
```""",
   'String s = "drago";\nSystem.out.println(s.equals("drago") + " " + s.compareTo("elfo"));',
   'Nella classe `Testi` completa `stessaParola(String a, String b)`: vero se sono uguali ignorando maiuscole e spazi ai lati (`strip()`).',
   cls('Testi', 'static boolean stessaParola(String a, String b) {\n    return a.strip().equalsIgnoreCase(b.strip());\n}'),
   'eq("maiuscole", Testi.stessaParola("Drago", "DRAGO"), true);\neq("spazi", Testi.stessaParola("  elfo ", "Elfo"), true);\neq("diverse", Testi.stessaParola("orco", "orchi"), false);\neq("oggetti diversi", Testi.stessaParola(new String("re"), "re"), true);',
   ['`a.strip()` toglie gli spazi ai lati.', '`equalsIgnoreCase`'], start=stub('Testi', [('boolean stessaParola(String a, String b)', 'a == b')])),
 L('03-indexof', 'Cercare: indexOf e contains',
   """```java
"banana".indexOf("nan")      // 2
"banana".indexOf("x")        // -1 (non c'è)
"banana".indexOf('a', 2)     // 3 (cerca da 2 in poi)
"banana".contains("ana")     // true
"banana".replace("a", "o")   // "bonono"
```""",
   'String f = "il drago rosso";\nSystem.out.println(f.contains("drago") + " " + f.indexOf("rosso"));',
   'Nella classe `Testi` completa `conta(String testo, String parola)`: quante volte compare `parola` (anche sovrapposta).',
   cls('Testi', 'static int conta(String testo, String parola) {\n    int n = 0;\n    int pos = testo.indexOf(parola);\n    while (pos != -1) {\n        n++;\n        pos = testo.indexOf(parola, pos + 1);\n    }\n    return n;\n}'),
   'eq("an", Testi.conta("banana", "an"), 2);\neq("sovrapposte", Testi.conta("aaa", "aa"), 2);\neq("nessuna", Testi.conta("ciao", "x"), 0);',
   ['Un ciclo finché `indexOf` non dà -1.', 'Riparti da `pos + 1`.'], start=stub('Testi', [('int conta(String testo, String parola)', '-1')])),
 L('04-stringbuilder', 'Costruire testo: StringBuilder',
   """Le `String` non si possono modificare: ogni `+` ne crea una nuova. Per costruire un testo pezzo per pezzo si usa `StringBuilder`:

```java
StringBuilder sb = new StringBuilder();
for (int i = 0; i < 3; i++) sb.append("ab");
sb.append('!');
sb.reverse();
String s = sb.toString();
```""",
   'StringBuilder sb = new StringBuilder("pixel");\nSystem.out.println(sb.reverse());',
   'Nella classe `Testi` completa `quadrato(int n)`: n righe di n `#` separate da `"\\n"` (senza a capo finale), con uno `StringBuilder`.',
   cls('Testi', 'static String quadrato(int n) {\n    StringBuilder sb = new StringBuilder();\n    for (int r = 0; r < n; r++) {\n        if (r > 0) sb.append("\\n");\n        for (int c = 0; c < n; c++) sb.append(\'#\');\n    }\n    return sb.toString();\n}'),
   'eq("2", Testi.quadrato(2), "##\\n##");\neq("3", Testi.quadrato(3), "###\\n###\\n###");\neq("0", Testi.quadrato(0), "");',
   ['`sb.append(\'#\')` in un ciclo annidato.', 'Aggiungi `"\\n"` solo tra le righe.'], start=stub('Testi', [('String quadrato(int n)', '""')])),
 L('05-split', 'Spezzare e unire: split e join',
   """- `s.split(" ")` spezza in un array di `String`; `split("\\\\s+")` spezza su uno o più spazi
- `String.join("-", parti)` unisce

```java
String[] p = "a,b,c".split(",");
String.join(" / ", p)   // "a / b / c"
```

Attenzione: se la stringa inizia con spazi, `split` dà prima una parola vuota: meglio fare `strip()` prima.""",
   'String[] p = "rosso verde blu".split(" ");\nSystem.out.println(p.length + " " + String.join("+", p));',
   'Nella classe `Testi` completa `slug(String titolo)`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).',
   cls('Testi', 'static String slug(String titolo) {\n    return String.join("-", titolo.strip().toLowerCase().split("\\\\s+"));\n}'),
   'eq("titolo", Testi.slug("  Il Drago  Rosso "), "il-drago-rosso");\neq("una parola", Testi.slug("Pixel"), "pixel");',
   ['Prima `strip()` e `toLowerCase()`.', '`split("\\\\s+")` e poi `String.join("-", ...)`.'], start=stub('Testi', [('String slug(String titolo)', '""')])),
 L('06-character', 'Caratteri e numeri',
   """- `Character.isDigit(c)`, `Character.isLetter(c)`, `Character.toUpperCase(c)`
- `Integer.parseInt("42")` → 42 (lancia `NumberFormatException` se non è un numero)
- `String.valueOf(7)` → `"7"`

```java
for (char c : s.toCharArray()) {
    if (Character.isDigit(c)) ...
}
```""",
   'int n = Integer.parseInt("12");\nSystem.out.println(n * 2 + " " + Character.isLetter(\'x\'));',
   'Nella classe `Testi` completa `sommaCifre(String s)`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4). `c - \'0\'` dà il valore di una cifra.',
   cls('Testi', "static int sommaCifre(String s) {\n    int t = 0;\n    for (char c : s.toCharArray()) {\n        if (Character.isDigit(c)) t += c - '0';\n    }\n    return t;\n}"),
   'eq("R2-D2", Testi.sommaCifre("R2-D2"), 4);\neq("data", Testi.sommaCifre("3/12"), 6);\neq("nessuna", Testi.sommaCifre("ciao"), 0);',
   ['`for (char c : s.toCharArray())`', "`t += c - '0';`"], start=stub('Testi', [('int sommaCifre(String s)', '-1')])),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Nella classe `Scriba` scrivi `static String acronimo(String frase)`: le iniziali maiuscole.', 'eq("PNG", Scriba.acronimo("portable network graphics"), "PNG");\neq("spazi", Scriba.acronimo("  ciao  mondo "), "CM");', ['`frase.strip().split("\\\\s+")`', 'Uno `StringBuilder` con `Character.toUpperCase(p.charAt(0))`.']),
   ('Aggiungi `static boolean palindroma(String s)` (ignora spazi e maiuscole).', 'eq("Anna", Scriba.palindroma("Anna"), true);\neq("frase", Scriba.palindroma("I topi non avevano nipoti"), true);\neq("no", Scriba.palindroma("pixel"), false);', ['`s.replace(" ", "").toLowerCase()`', 'Confrontala con `new StringBuilder(p).reverse().toString()` usando `equals`.']),
   ('Aggiungi `static String censura(String frase, String parola)`: ogni occorrenza diventa tanti `*`.', 'eq("bug", Scriba.censura("un bug e un altro bug", "bug"), "un *** e un altro ***");\neq("niente", Scriba.censura("tutto ok", "bug"), "tutto ok");', ['`"*".repeat(parola.length())`', '`frase.replace(parola, ...)`']),
 ], cls('Scriba', 'static String acronimo(String frase) {\n    StringBuilder sb = new StringBuilder();\n    for (String p : frase.strip().split("\\\\s+")) {\n        if (!p.isEmpty()) sb.append(Character.toUpperCase(p.charAt(0)));\n    }\n    return sb.toString();\n}\n\nstatic boolean palindroma(String s) {\n    String p = s.replace(" ", "").toLowerCase();\n    return p.equals(new StringBuilder(p).reverse().toString());\n}\n\nstatic String censura(String frase, String parola) {\n    return frase.replace(parola, "*".repeat(parola.length()));\n}'),
   cls('Scriba', '// scrivi qui i metodi static')))

# ------------------------------------------------------------ 6
sec('Array e liste', 'array, for-each, Arrays, ArrayList, List, Collections', [
 L('01-array', 'Array',
   """Un **array** ha una lunghezza fissa e gli indici partono da 0:

```java
int[] voti = {7, 9, 6};
voti[0]         // 7
voti.length     // 3 (senza parentesi!)
int[] vuoti = new int[5];   // cinque zeri
```""",
   'int[] n = {4, 8, 15};\nSystem.out.println(n[1] + n[2]);',
   'Nella classe `Arr` completa `ultimo(int[] v)`: l\'ultimo elemento, oppure -1 se l\'array è vuoto.',
   cls('Arr', 'static int ultimo(int[] v) {\n    if (v.length == 0) return -1;\n    return v[v.length - 1];\n}'),
   'eq("tre", Arr.ultimo(new int[]{4, 8, 15}), 15);\neq("vuoto", Arr.ultimo(new int[0]), -1);',
   ['`v.length == 0`', 'L\'ultimo è `v[v.length - 1]`.'], start=stub('Arr', [('int ultimo(int[] v)', '0')])),
 L('02-foreach', 'Scorrere: for-each',
   """Il ciclo **for-each** scorre tutti gli elementi senza indici:

```java
int somma = 0;
for (int v : voti) somma += v;
```""",
   'String[] zaino = {"spada", "mappa"};\nfor (String o : zaino) System.out.println(o);',
   'Nella classe `Arr` completa `media(int[] v)` (0 se vuoto).',
   cls('Arr', 'static double media(int[] v) {\n    if (v.length == 0) return 0;\n    int s = 0;\n    for (int x : v) s += x;\n    return (double) s / v.length;\n}'),
   'eq("4 voti", Arr.media(new int[]{6, 7, 8, 10}), 7.75);\neq("vuoto", Arr.media(new int[0]), 0.0);',
   ['`for (int x : v) s += x;`', 'Il cast `(double)` per la virgola.'], start=stub('Arr', [('double media(int[] v)', '-1')])),
 L('03-arrays', 'La classe Arrays',
   """`java.util.Arrays` ha metodi pronti per gli array:

```java
import java.util.*;

int[] v = {5, 2, 9};
Arrays.sort(v);                  // {2, 5, 9}
Arrays.toString(v)               // "[2, 5, 9]"
int[] c = Arrays.copyOf(v, 2);   // {2, 5}
```""",
   'int[] v = {3, 1, 2};\nArrays.sort(v);\nSystem.out.println(Arrays.toString(v));',
   'Nella classe `Arr` completa `podio(int[] punteggi)`: un **nuovo** array con i 3 punteggi più alti dal più alto (senza modificare l\'originale).',
   cls('Arr', 'static int[] podio(int[] punteggi) {\n    int[] c = punteggi.clone();\n    Arrays.sort(c);\n    int n = c.length;\n    return new int[]{c[n - 1], c[n - 2], c[n - 3]};\n}', UT),
   'int[] p = {40, 90, 10, 70, 85};\neq("podio", Arr.podio(p), new int[]{90, 85, 70});\neq("originale", p, new int[]{40, 90, 10, 70, 85});',
   ['Copia con `punteggi.clone()` e ordina la copia.', 'I più alti sono in fondo.'], start=stub('Arr', [('int[] podio(int[] punteggi)', 'punteggi')], UT)),
 L('04-arraylist', 'Liste che crescono: ArrayList',
   """Un `ArrayList` cresce e si accorcia. Contiene **oggetti**: per i numeri si usa `Integer` invece di `int`.

```java
List<String> zaino = new ArrayList<>();
zaino.add("spada");
zaino.add("mappa");
zaino.get(0)        // "spada"
zaino.size()        // 2
zaino.remove("mappa");
zaino.contains("spada")   // true
```""",
   'List<Integer> n = new ArrayList<>(List.of(1, 2));\nn.add(3);\nSystem.out.println(n);',
   'Nella classe `Liste` completa `pari(List<Integer> numeri)`: una nuova lista con i soli pari.',
   cls('Liste', 'static List<Integer> pari(List<Integer> numeri) {\n    List<Integer> r = new ArrayList<>();\n    for (int n : numeri) {\n        if (n % 2 == 0) r.add(n);\n    }\n    return r;\n}', UT),
   'eq("pari", Liste.pari(List.of(1, 2, 3, 4, 6)), List.of(2, 4, 6));\neq("nessuno", Liste.pari(List.of(1, 3)), List.of());',
   ['`List<Integer> r = new ArrayList<>();`', '`r.add(n)` se è pari.'], start=stub('Liste', [('List<Integer> pari(List<Integer> numeri)', 'null')], UT)),
 L('05-modificare', 'Modificare una lista',
   """```java
lista.add(0, x);         // inserisce in testa
lista.remove(0);         // toglie il primo (per indice)
lista.set(1, y);         // sostituisce
lista.indexOf(x)         // posizione o -1
```

Attenzione: con una `List<Integer>`, `remove(3)` toglie l'elemento in **posizione** 3; per togliere il **valore** 3 serve `remove(Integer.valueOf(3))`.""",
   'List<String> c = new ArrayList<>(List.of("Ada", "Bob"));\nc.add(0, "Zoe");\nSystem.out.println(c);',
   'Nella classe `Liste` completa `turno(List<String> coda, String nuovo)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.',
   cls('Liste', 'static String turno(List<String> coda, String nuovo) {\n    coda.add(nuovo);\n    return coda.remove(0);\n}', UT),
   'List<String> c = new ArrayList<>(List.of("Ada", "Bob"));\neq("esce il primo", Liste.turno(c, "Cid"), "Ada");\neq("coda", c, List.of("Bob", "Cid"));',
   ['`coda.add(nuovo);`', '`remove(0)` restituisce l\'elemento tolto.'], start=stub('Liste', [('String turno(List<String> coda, String nuovo)', '""')], UT)),
 L('06-collections', 'Ordinare liste: Collections',
   """```java
Collections.sort(lista);                       // crescente
lista.sort(Comparator.reverseOrder());         // decrescente
Collections.max(lista)
Collections.frequency(lista, x)                // quante volte
```""",
   'List<Integer> v = new ArrayList<>(List.of(5, 20, 3));\nCollections.sort(v);\nSystem.out.println(v + " " + Collections.max(v));',
   'Nella classe `Liste` completa `ordinateUniche(List<String> parole)`: una nuova lista senza doppioni, in ordine alfabetico.',
   cls('Liste', 'static List<String> ordinateUniche(List<String> parole) {\n    List<String> r = new ArrayList<>();\n    for (String p : parole) {\n        if (!r.contains(p)) r.add(p);\n    }\n    Collections.sort(r);\n    return r;\n}', UT),
   'eq("uniche", Liste.ordinateUniche(List.of("mappa", "corda", "mappa", "arco")), List.of("arco", "corda", "mappa"));',
   ['Aggiungi solo se `!r.contains(p)`.', 'Poi `Collections.sort(r)`.'], start=stub('Liste', [('List<String> ordinateUniche(List<String> parole)', 'parole')], UT)),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Nella classe `Stiva` scrivi `static int conta(int[] v, int x)`.', 'eq("tre 1", Stiva.conta(new int[]{1, 3, 1, 1}, 1), 3);\neq("nessuno", Stiva.conta(new int[]{2}, 9), 0);', ['Un for-each e un contatore.', 'Confronta `n == x`.']),
   ('Aggiungi `static List<String> aggiungiUnico(List<String> lista, String oggetto)`: aggiunge solo se manca e restituisce la lista.', 'eq("aggiunto", Stiva.aggiungiUnico(new ArrayList<>(List.of("a")), "b"), List.of("a", "b"));\neq("doppione", Stiva.aggiungiUnico(new ArrayList<>(List.of("a")), "a"), List.of("a"));', ['`if (!lista.contains(oggetto))`', 'Poi `return lista;`']),
   ('Aggiungi `static List<Integer> unisciOrdinate(List<Integer> a, List<Integer> b)`: una nuova lista con tutti gli elementi, ordinata.', 'eq("unite", Stiva.unisciOrdinate(List.of(5, 1), List.of(3, 9)), List.of(1, 3, 5, 9));', ['`new ArrayList<>(a)` copia a.', '`addAll(b)` e poi `Collections.sort`.']),
 ], cls('Stiva', 'static int conta(int[] v, int x) {\n    int c = 0;\n    for (int n : v) if (n == x) c++;\n    return c;\n}\n\nstatic List<String> aggiungiUnico(List<String> lista, String oggetto) {\n    if (!lista.contains(oggetto)) lista.add(oggetto);\n    return lista;\n}\n\nstatic List<Integer> unisciOrdinate(List<Integer> a, List<Integer> b) {\n    List<Integer> r = new ArrayList<>(a);\n    r.addAll(b);\n    Collections.sort(r);\n    return r;\n}', UT),
   cls('Stiva', '// scrivi qui i metodi static', UT)))

# ------------------------------------------------------------ 7
sec('Mappe e insiemi', 'HashMap, getOrDefault, contare con merge, scorrere, Set, TreeMap', [
 L('01-hashmap', 'Dizionari: HashMap',
   """Una `Map` associa chiavi e valori:

```java
Map<String, Integer> prezzi = new HashMap<>();
prezzi.put("spada", 50);
prezzi.get("spada")          // 50
prezzi.get("arco")           // null: non c'è
prezzi.containsKey("arco")   // false
prezzi.size()
```""",
   'Map<String, String> capitali = new HashMap<>();\ncapitali.put("Italia", "Roma");\nSystem.out.println(capitali.get("Italia"));',
   'Nella classe `Mappe` completa `drago()`: crea una mappa con `"vita"` → 100 e `"forza"` → 12, togli 30 alla vita, aggiungi `"livello"` → 5 e restituiscila.',
   cls('Mappe', 'static Map<String, Integer> drago() {\n    Map<String, Integer> d = new HashMap<>();\n    d.put("vita", 100);\n    d.put("forza", 12);\n    d.put("vita", d.get("vita") - 30);\n    d.put("livello", 5);\n    return d;\n}', UT),
   'eq("drago", Mappe.drago(), Map.of("vita", 70, "forza", 12, "livello", 5));',
   ['`put` aggiunge o sostituisce.', '`d.put("vita", d.get("vita") - 30);`'], start=stub('Mappe', [('Map<String, Integer> drago()', 'null')], UT)),
 L('02-default', 'Chiavi che mancano: getOrDefault',
   """`get` su una chiave che manca dà `null` (e con un `int` causerebbe un errore!). `getOrDefault` dà un valore di riserva:

```java
prezzi.getOrDefault("arco", 0)   // 0 se manca
```""",
   'Map<String, Integer> p = Map.of("mela", 1);\nSystem.out.println(p.getOrDefault("pera", -1));',
   'Nella classe `Mappe` completa `prezzo(Map<String, Integer> listino, String oggetto)`: il prezzo oppure -1.',
   cls('Mappe', 'static int prezzo(Map<String, Integer> listino, String oggetto) {\n    return listino.getOrDefault(oggetto, -1);\n}', UT),
   'Map<String, Integer> l = Map.of("spada", 50, "sasso", 0);\neq("presente", Mappe.prezzo(l, "spada"), 50);\neq("gratis", Mappe.prezzo(l, "sasso"), 0);\neq("assente", Mappe.prezzo(l, "arco"), -1);',
   ['`listino.getOrDefault(oggetto, -1)`', 'Una sola riga!'], start=stub('Mappe', [('int prezzo(Map<String, Integer> listino, String oggetto)', '0')], UT)),
 L('03-contare', 'Contare con merge',
   """Per contare, `merge(chiave, 1, Integer::sum)` aggiunge 1 al valore (o lo crea a 1 se manca):

```java
Map<String, Integer> c = new HashMap<>();
for (String p : parole) c.merge(p, 1, Integer::sum);
```""",
   'Map<Character, Integer> c = new HashMap<>();\nfor (char l : "mamma".toCharArray()) c.merge(l, 1, Integer::sum);\nSystem.out.println(c.get(\'m\'));',
   'Nella classe `Mappe` completa `contaParole(String frase)`: parola (minuscola) → quante volte compare.',
   cls('Mappe', 'static Map<String, Integer> contaParole(String frase) {\n    Map<String, Integer> c = new HashMap<>();\n    for (String p : frase.toLowerCase().strip().split("\\\\s+")) {\n        c.merge(p, 1, Integer::sum);\n    }\n    return c;\n}', UT),
   'eq("conteggi", Mappe.contaParole("Il gatto e il topo"), Map.of("il", 2, "gatto", 1, "e", 1, "topo", 1));',
   ['Spezza con `split("\\\\s+")`.', '`c.merge(p, 1, Integer::sum);`'], start=stub('Mappe', [('Map<String, Integer> contaParole(String frase)', 'null')], UT)),
 L('04-scorrere', 'Scorrere una mappa: TreeMap',
   """Una `HashMap` non ha un ordine preciso. Una `TreeMap` tiene le chiavi **ordinate**. Si scorre con `entrySet()`:

```java
Map<String, Integer> voti = new TreeMap<>(Map.of("Zoe", 7, "Ada", 9));
for (Map.Entry<String, Integer> e : voti.entrySet()) {
    System.out.println(e.getKey() + ": " + e.getValue());   // Ada prima di Zoe
}
```""",
   'Map<String, Integer> m = new TreeMap<>(Map.of("b", 2, "a", 1));\nSystem.out.println(m);',
   'Nella classe `Mappe` completa `promossi(Map<String, Integer> voti)`: la lista dei nomi con voto almeno 6, in ordine alfabetico.',
   cls('Mappe', 'static List<String> promossi(Map<String, Integer> voti) {\n    List<String> r = new ArrayList<>();\n    for (Map.Entry<String, Integer> e : new TreeMap<>(voti).entrySet()) {\n        if (e.getValue() >= 6) r.add(e.getKey());\n    }\n    return r;\n}', UT),
   'eq("promossi", Mappe.promossi(Map.of("Zoe", 7, "Bob", 5, "Ada", 6, "Cid", 10)), List.of("Ada", "Cid", "Zoe"));',
   ['`new TreeMap<>(voti)` ordina le chiavi.', '`e.getKey()` e `e.getValue()`.'], start=stub('Mappe', [('List<String> promossi(Map<String, Integer> voti)', 'null')], UT)),
 L('05-set', 'Insiemi: Set',
   """Un `Set` non ha doppioni. `HashSet` è veloce; `TreeSet` li tiene in ordine.

```java
Set<String> visti = new HashSet<>();
visti.add("a");
visti.add("a");     // ignorato
visti.contains("a") // true
Set<Integer> ordinati = new TreeSet<>(List.of(3, 1, 2));   // [1, 2, 3]
```""",
   'Set<Character> l = new TreeSet<>();\nfor (char c : "mamma".toCharArray()) l.add(c);\nSystem.out.println(l);',
   'Nella classe `Mappe` completa `primoRipetuto(List<String> v)`: il primo elemento che compare per la seconda volta, oppure `null`.',
   cls('Mappe', 'static String primoRipetuto(List<String> v) {\n    Set<String> visti = new HashSet<>();\n    for (String x : v) {\n        if (!visti.add(x)) return x;\n    }\n    return null;\n}', UT),
   'eq("ripetuto", Mappe.primoRipetuto(List.of("a", "b", "c", "b", "a")), "b");\neq("nessuno", Mappe.primoRipetuto(List.of("x", "y")), null);',
   ['`visti.add(x)` restituisce `false` se c\'era già!', 'Altrimenti `return null;`'], start=stub('Mappe', [('String primoRipetuto(List<String> v)', '""')], UT)),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in mappe.', [
   ('Nella classe `Biblioteca` scrivi `static Map<Character, List<String>> perIniziale(List<String> nomi)` (nell\'ordine originale).', 'Map<Character, List<String>> g = Biblioteca.perIniziale(List.of("Ada", "Bob", "Alan"));\neq("A", g.get(\'A\'), List.of("Ada", "Alan"));\neq("B", g.get(\'B\'), List.of("Bob"));', ['`g.computeIfAbsent(n.charAt(0), k -> new ArrayList<>()).add(n);`', 'Oppure controlla prima con `containsKey`.']),
   ('Aggiungi `static String piuFrequente(List<String> v)` (a parità, il primo in ordine alfabetico).', 'eq("frequente", Biblioteca.piuFrequente(List.of("b", "a", "b", "a", "c")), "a");', ['Conta in una `TreeMap` (già ordinata).', 'Aggiorna solo se il conteggio è strettamente maggiore.']),
   ('Aggiungi `static List<String> mancanti(List<String> richiesti, List<String> posseduti)`: i richiesti non posseduti, ordinati e senza doppioni.', 'eq("mancanti", Biblioteca.mancanti(List.of("mappa", "corda", "torcia", "mappa"), List.of("corda")), List.of("mappa", "torcia"));', ['Un `TreeSet` con i richiesti.', '`removeAll(posseduti)` e poi `new ArrayList<>(set)`.']),
 ], cls('Biblioteca', 'static Map<Character, List<String>> perIniziale(List<String> nomi) {\n    Map<Character, List<String>> g = new HashMap<>();\n    for (String n : nomi) g.computeIfAbsent(n.charAt(0), k -> new ArrayList<>()).add(n);\n    return g;\n}\n\nstatic String piuFrequente(List<String> v) {\n    Map<String, Integer> c = new TreeMap<>();\n    for (String x : v) c.merge(x, 1, Integer::sum);\n    String best = null;\n    int n = 0;\n    for (Map.Entry<String, Integer> e : c.entrySet()) {\n        if (e.getValue() > n) {\n            best = e.getKey();\n            n = e.getValue();\n        }\n    }\n    return best;\n}\n\nstatic List<String> mancanti(List<String> richiesti, List<String> posseduti) {\n    Set<String> s = new TreeSet<>(richiesti);\n    s.removeAll(posseduti);\n    return new ArrayList<>(s);\n}', UT),
   cls('Biblioteca', '// scrivi qui i metodi static', UT)))

# ------------------------------------------------------------ 8
sec('Classi e oggetti', 'campi e costruttori, private e getter, metodi, toString, equals, record', [
 L('01-classe', 'Classi e oggetti',
   """Una **classe** è uno stampo; con `new` si creano gli **oggetti**. Il **costruttore** ha il nome della classe e prepara l'oggetto; `this` indica l'oggetto stesso.

```java
class Eroe {
    String nome;
    int vita;

    Eroe(String nome) {
        this.nome = nome;
        this.vita = 100;
    }
}
Eroe ada = new Eroe("Ada");
ada.vita -= 10;
```""",
   'class Punto {\n    int x, y;\n    Punto(int x, int y) { this.x = x; this.y = y; }\n}',
   'Crea la classe `Pozione` con i campi `nome`, `potenza` e `usata` (boolean) e il costruttore `Pozione(String nome, int potenza)` (`usata` parte da `false`).',
   'class Pozione {\n    String nome;\n    int potenza;\n    boolean usata;\n\n    Pozione(String nome, int potenza) {\n        this.nome = nome;\n        this.potenza = potenza;\n        this.usata = false;\n    }\n}\n',
   'Pozione p = new Pozione("cura", 20);\neq("nome", p.nome, "cura");\neq("potenza", p.potenza, 20);\neq("non usata", p.usata, false);',
   ['Il costruttore non ha tipo di ritorno.', '`this.nome = nome;`'], start='class Pozione {\n    // scrivi qui\n}\n'),
 L('02-metodi', 'Metodi degli oggetti',
   """I metodi **senza** `static` lavorano sull'oggetto e ne usano i campi:

```java
class Rettangolo {
    int base, altezza;
    Rettangolo(int b, int h) { base = b; altezza = h; }
    int area() { return base * altezza; }
}
new Rettangolo(3, 4).area()   // 12
```""",
   'class Contatore {\n    int n;\n    void incrementa() { n++; }\n}',
   'Crea la classe `Rettangolo` (costruttore con base e altezza) con i metodi `area()`, `perimetro()` e `quadrato()`.',
   'class Rettangolo {\n    int base, altezza;\n\n    Rettangolo(int base, int altezza) {\n        this.base = base;\n        this.altezza = altezza;\n    }\n\n    int area() {\n        return base * altezza;\n    }\n\n    int perimetro() {\n        return 2 * (base + altezza);\n    }\n\n    boolean quadrato() {\n        return base == altezza;\n    }\n}\n',
   'Rettangolo r = new Rettangolo(3, 4);\neq("area", r.area(), 12);\neq("perimetro", r.perimetro(), 14);\neq("non quadrato", r.quadrato(), false);\neq("quadrato", new Rettangolo(2, 2).quadrato(), true);',
   ['Niente `static` nei metodi.', 'Usano direttamente `base` e `altezza`.'], start='class Rettangolo {\n    // scrivi qui\n}\n'),
 L('03-private', 'Incapsulamento: private e getter',
   """I campi `private` non si toccano da fuori: si leggono con un **getter** e si cambiano con metodi che controllano i valori.

```java
class Conto {
    private int saldo;
    int getSaldo() { return saldo; }
    boolean preleva(int x) {
        if (x > saldo) return false;
        saldo -= x;
        return true;
    }
}
```""",
   'class Moneta {\n    private final int valore;\n    Moneta(int v) { valore = v; }\n    int getValore() { return valore; }\n}',
   'Crea la classe `Eroe` con `nome` e `vita` privati, costruttore `Eroe(String nome)` (vita 100), `getVita()`, `colpito(int danno)` (minimo 0) e `cura(int n)` (massimo 100).',
   'class Eroe {\n    private String nome;\n    private int vita;\n\n    Eroe(String nome) {\n        this.nome = nome;\n        this.vita = 100;\n    }\n\n    int getVita() {\n        return vita;\n    }\n\n    void colpito(int danno) {\n        vita = Math.max(vita - danno, 0);\n    }\n\n    void cura(int n) {\n        vita = Math.min(vita + n, 100);\n    }\n}\n',
   'Eroe e = new Eroe("Ada");\ne.colpito(30);\neq("colpo", e.getVita(), 70);\ne.cura(50);\neq("massimo 100", e.getVita(), 100);\ne.colpito(500);\neq("minimo 0", e.getVita(), 0);',
   ['`Math.max` e `Math.min` tengono i limiti.', 'I campi sono `private`.'], start='class Eroe {\n    // scrivi qui\n}\n'),
 L('04-tostring', 'Descrivere un oggetto: toString',
   """`toString()` dice come trasformare l'oggetto in testo: lo usano `println` e il `+` con le stringhe. Si scrive con `@Override` perché **ridefinisce** un metodo che tutti gli oggetti hanno.

```java
@Override
public String toString() {
    return nome + " (" + vita + " PV)";
}
```""",
   'class Oro {\n    int n;\n    Oro(int n) { this.n = n; }\n    @Override\n    public String toString() { return n + " oro"; }\n}',
   'Crea la classe `Mostro` con `nome` e `livello` (costruttore con entrambi) e `toString()` che restituisce ad esempio `Slime (lv 3)`.',
   'class Mostro {\n    String nome;\n    int livello;\n\n    Mostro(String nome, int livello) {\n        this.nome = nome;\n        this.livello = livello;\n    }\n\n    @Override\n    public String toString() {\n        return nome + " (lv " + livello + ")";\n    }\n}\n',
   'eq("toString", new Mostro("Slime", 3).toString(), "Slime (lv 3)");\neq("con +", "" + new Mostro("Topo", 1), "Topo (lv 1)");',
   ['`public String toString()` con `@Override`.', 'Deve essere `public`.'], start='class Mostro {\n    // scrivi qui\n}\n'),
 L('05-equals', 'Uguaglianza: equals',
   """Come per le stringhe, `==` tra oggetti controlla se sono **lo stesso** oggetto. Per confrontare il contenuto si ridefinisce `equals` (e insieme `hashCode`, per farli funzionare nelle mappe e negli insiemi):

```java
@Override
public boolean equals(Object o) {
    if (!(o instanceof Punto p)) return false;
    return x == p.x && y == p.y;
}

@Override
public int hashCode() {
    return Objects.hash(x, y);
}
```""",
   'Object o = "ciao";\nif (o instanceof String s) System.out.println(s.length());',
   'Crea la classe `Carta` con `valore` (int) e `seme` (String), costruttore, `equals` e `hashCode`.',
   'import java.util.*;\n\nclass Carta {\n    int valore;\n    String seme;\n\n    Carta(int valore, String seme) {\n        this.valore = valore;\n        this.seme = seme;\n    }\n\n    @Override\n    public boolean equals(Object o) {\n        if (!(o instanceof Carta c)) return false;\n        return valore == c.valore && seme.equals(c.seme);\n    }\n\n    @Override\n    public int hashCode() {\n        return Objects.hash(valore, seme);\n    }\n}\n',
   'check("uguali", new Carta(7, "cuori").equals(new Carta(7, "cuori")), "stessa carta");\ncheck("diverse", !new Carta(7, "cuori").equals(new Carta(7, "picche")), "seme diverso");\nSet<Carta> s = new HashSet<>(List.of(new Carta(1, "fiori"), new Carta(1, "fiori")));\neq("nel set", s.size(), 1);',
   ['`if (!(o instanceof Carta c)) return false;`', 'Le `String` si confrontano con `equals`.'], start='import java.util.*;\n\nclass Carta {\n    // scrivi qui\n}\n'),
 L('06-record', 'Classi di soli dati: record',
   """Un **record** crea in una riga una classe immutabile con costruttore, getter, `equals`, `hashCode` e `toString`:

```java
record Punto(int x, int y) {
    int somma() { return x + y; }   // si possono aggiungere metodi
}
Punto p = new Punto(3, 4);
p.x()                        // 3 (getter con le parentesi)
p.equals(new Punto(3, 4))    // true
```""",
   'record Gemma(String colore, int valore) {}\nSystem.out.println(new Gemma("rubino", 50));',
   'Crea il record `Oggetto(String nome, int prezzo, int quantita)` con il metodo `totale()`.',
   'record Oggetto(String nome, int prezzo, int quantita) {\n    int totale() {\n        return prezzo * quantita;\n    }\n}\n',
   'Oggetto o = new Oggetto("pozione", 5, 3);\neq("totale", o.totale(), 15);\neq("getter", o.nome(), "pozione");\ncheck("uguaglianza", o.equals(new Oggetto("pozione", 5, 3)), "due record con gli stessi valori sono uguali");',
   ['`record Oggetto(String nome, int prezzo, int quantita) { ... }`', 'Dentro, `prezzo` e `quantita` si usano direttamente.'], start='// scrivi qui il record Oggetto\n'),
], B('Boss: l\'arena degli oggetti', 'Nell\'arena combattono oggetti.', [
   ('Crea la classe `Combattente` con `nome`, `vita`, `forza` privati, costruttore, getter `getNome()` e `getVita()`, e i metodi `vivo()` e `subisci(int d)` (vita minima 0).', 'Combattente c = new Combattente("A", 30, 10);\nc.subisci(12);\neq("vita", c.getVita(), 18);\nc.subisci(100);\neq("minimo 0", c.getVita(), 0);\neq("sconfitto", c.vivo(), false);', ['Campi `private`, metodi senza `static`.', '`vita = Math.max(vita - d, 0);`']),
   ('Aggiungi `colpisci(Combattente altro)` e `toString()` → `"A: 30 PV"`.', 'Combattente a = new Combattente("A", 30, 10);\nCombattente b = new Combattente("B", 15, 4);\na.colpisci(b);\neq("colpo", b.getVita(), 5);\neq("toString", a.toString(), "A: 30 PV");', ['`altro.subisci(forza);`', 'Ricorda `@Override` e `public`.']),
   ('Crea la classe `Arena` con `static String duello(Combattente a, Combattente b)`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", Arena.duello(new Combattente("Ada", 20, 8), new Combattente("Bob", 30, 5)), "Ada");', ['`while (a.vivo() && b.vivo())`', 'b risponde solo se è vivo.']),
 ], 'class Combattente {\n    private String nome;\n    private int vita, forza;\n\n    Combattente(String nome, int vita, int forza) {\n        this.nome = nome;\n        this.vita = vita;\n        this.forza = forza;\n    }\n\n    String getNome() { return nome; }\n    int getVita() { return vita; }\n    boolean vivo() { return vita > 0; }\n\n    void subisci(int d) {\n        vita = Math.max(vita - d, 0);\n    }\n\n    void colpisci(Combattente altro) {\n        altro.subisci(forza);\n    }\n\n    @Override\n    public String toString() {\n        return nome + ": " + vita + " PV";\n    }\n}\n\nclass Arena {\n    static String duello(Combattente a, Combattente b) {\n        while (a.vivo() && b.vivo()) {\n            a.colpisci(b);\n            if (b.vivo()) b.colpisci(a);\n        }\n        return a.vivo() ? a.getNome() : b.getNome();\n    }\n}\n',
   'class Combattente {\n    // scrivi qui\n}\n'))

# ------------------------------------------------------------ 9
sec('Ereditarietà ed eccezioni', 'extends e super, override e polimorfismo, abstract, interface, try/catch, eccezioni tue', [
 L('01-extends', 'Ereditarietà: extends e super',
   """Con `extends` una classe eredita campi e metodi; `super(...)` chiama il costruttore della madre:

```java
class Personaggio {
    String nome;
    Personaggio(String nome) { this.nome = nome; }
    String saluta() { return "Ciao, sono " + nome; }
}

class Mago extends Personaggio {
    int mana = 50;
    Mago(String nome) { super(nome); }
}
```""",
   'class Animale { int zampe = 4; }\nclass Gatto extends Animale { boolean fusa = true; }',
   'Data la classe `Personaggio`, crea `Mago` con `mana` (parte da 50) e il metodo `boolean incanta(int costo)`.',
   'class Personaggio {\n    String nome;\n\n    Personaggio(String nome) {\n        this.nome = nome;\n    }\n\n    String saluta() {\n        return "Ciao, sono " + nome;\n    }\n}\n\nclass Mago extends Personaggio {\n    int mana = 50;\n\n    Mago(String nome) {\n        super(nome);\n    }\n\n    boolean incanta(int costo) {\n        if (costo > mana) return false;\n        mana -= costo;\n        return true;\n    }\n}\n',
   'Mago m = new Mago("Merlo");\neq("saluta ereditato", m.saluta(), "Ciao, sono Merlo");\neq("incanta", m.incanta(20), true);\neq("mana", m.mana, 30);\neq("non basta", m.incanta(40), false);\ncheck("è un Personaggio", m instanceof Personaggio);',
   ['`class Mago extends Personaggio`', 'Il costruttore inizia con `super(nome);`'],
   start='class Personaggio {\n    String nome;\n\n    Personaggio(String nome) {\n        this.nome = nome;\n    }\n\n    String saluta() {\n        return "Ciao, sono " + nome;\n    }\n}\n\n// scrivi qui la classe Mago\n'),
 L('02-override', 'Ridefinire: override e polimorfismo',
   """Una figlia può **ridefinire** un metodo della madre (`@Override`). Una variabile del tipo della madre può contenere una figlia, e viene chiamata la versione giusta (**polimorfismo**):

```java
class Animale { String verso() { return "..."; } }
class Gatto extends Animale {
    @Override
    String verso() { return "miao"; }
}
Animale a = new Gatto();
a.verso();   // "miao"
```""",
   'class A { int f() { return 1; } }\nclass B extends A { @Override int f() { return 2; } }',
   'Data la classe `Nemico` (danno 1), crea `Drago` (danno 10) e `Slime` (danno 1, nome `"slime"`), e la classe `Ondata` con `static int dannoTotale(List<Nemico> v)`.',
   'import java.util.*;\n\nclass Nemico {\n    int danno() { return 1; }\n    String nome() { return "nemico"; }\n}\n\nclass Drago extends Nemico {\n    @Override\n    int danno() { return 10; }\n\n    @Override\n    String nome() { return "drago"; }\n}\n\nclass Slime extends Nemico {\n    @Override\n    String nome() { return "slime"; }\n}\n\nclass Ondata {\n    static int dannoTotale(List<Nemico> v) {\n        int t = 0;\n        for (Nemico n : v) t += n.danno();\n        return t;\n    }\n}\n',
   'Nemico d = new Drago();\neq("drago", d.danno(), 10);\neq("slime nome", new Slime().nome(), "slime");\neq("slime danno", new Slime().danno(), 1);\neq("totale", Ondata.dannoTotale(List.of(new Drago(), new Slime(), new Drago())), 21);',
   ['`class Drago extends Nemico` con `@Override int danno()`.', 'Nel totale chiami `n.danno()` senza sapere che nemico è.'],
   start='import java.util.*;\n\nclass Nemico {\n    int danno() { return 1; }\n    String nome() { return "nemico"; }\n}\n\n// scrivi qui Drago, Slime e Ondata\n'),
 L('03-abstract', 'Classi astratte',
   """Una classe `abstract` non si può creare con `new`; i suoi metodi `abstract` non hanno corpo e le figlie **devono** scriverli:

```java
abstract class Forma {
    abstract double area();
    String descrivi() { return "area " + area(); }
}
class Quadrato extends Forma {
    double lato;
    Quadrato(double l) { lato = l; }
    @Override
    double area() { return lato * lato; }
}
```""",
   'abstract class Suono {\n    abstract String emetti();\n}',
   'Data la classe astratta `Forma`, crea `Cerchio` (raggio, area `3.14 * r * r`) e `Rett` (base, altezza) e la classe `Forme` con `static double areaTotale(List<Forma> forme)`.',
   'import java.util.*;\n\nabstract class Forma {\n    abstract double area();\n}\n\nclass Cerchio extends Forma {\n    double r;\n\n    Cerchio(double r) {\n        this.r = r;\n    }\n\n    @Override\n    double area() {\n        return 3.14 * r * r;\n    }\n}\n\nclass Rett extends Forma {\n    double b, h;\n\n    Rett(double b, double h) {\n        this.b = b;\n        this.h = h;\n    }\n\n    @Override\n    double area() {\n        return b * h;\n    }\n}\n\nclass Forme {\n    static double areaTotale(List<Forma> forme) {\n        double t = 0;\n        for (Forma f : forme) t += f.area();\n        return t;\n    }\n}\n',
   'eq("cerchio", new Cerchio(10).area(), 314.0);\neq("totale", Forme.areaTotale(List.of(new Cerchio(10), new Rett(2, 3))), 320.0);\neq("vuoto", Forme.areaTotale(List.of()), 0.0);',
   ['Ogni figlia ha `@Override double area()`.', 'Nel totale: `f.area()`.'],
   start='import java.util.*;\n\nabstract class Forma {\n    abstract double area();\n}\n\n// scrivi qui Cerchio, Rett e Forme\n'),
 L('04-interface', 'Interfacce',
   """Un'**interfaccia** elenca dei metodi che una classe promette di avere (`implements`). Una classe può implementarne **più** di una.

```java
interface Volante {
    String vola();
}
class Drago implements Volante {
    public String vola() { return "il drago vola"; }
}
```

I metodi di un'interfaccia sono `public`: anche nella classe vanno dichiarati `public`.""",
   'interface Saluto {\n    String ciao();\n}\nclass Gatto implements Saluto {\n    public String ciao() { return "miao"; }\n}',
   'Crea l\'interfaccia `Incantesimo` con `int costo()` e `String nome()`, le classi `Fuoco` (costo 5, nome `"fuoco"`) e `Gelo` (costo 3, `"gelo"`), e la classe `Grimorio` con `static int costoTotale(List<Incantesimo> v)`.',
   'import java.util.*;\n\ninterface Incantesimo {\n    int costo();\n    String nome();\n}\n\nclass Fuoco implements Incantesimo {\n    public int costo() { return 5; }\n    public String nome() { return "fuoco"; }\n}\n\nclass Gelo implements Incantesimo {\n    public int costo() { return 3; }\n    public String nome() { return "gelo"; }\n}\n\nclass Grimorio {\n    static int costoTotale(List<Incantesimo> v) {\n        int t = 0;\n        for (Incantesimo i : v) t += i.costo();\n        return t;\n    }\n}\n',
   'Incantesimo i = new Fuoco();\neq("fuoco", i.costo(), 5);\neq("gelo nome", new Gelo().nome(), "gelo");\neq("totale", Grimorio.costoTotale(List.of(new Fuoco(), new Gelo(), new Gelo())), 11);',
   ['`class Fuoco implements Incantesimo`', 'I metodi implementati sono `public`.'], start='import java.util.*;\n\n// scrivi qui l\'interfaccia, le classi e Grimorio\n'),
 L('05-try-catch', 'Gestire gli errori: try e catch',
   """Quando qualcosa va storto Java **lancia un'eccezione**. Con `try`/`catch` la si cattura invece di far fermare il programma:

```java
try {
    int n = Integer.parseInt("ciao");
} catch (NumberFormatException e) {
    System.out.println("non è un numero");
}
```

`finally` (facoltativo) viene eseguito sempre.""",
   'try {\n    int[] v = new int[2];\n    v[5] = 1;\n} catch (ArrayIndexOutOfBoundsException e) {\n    System.out.println("fuori dall\'array");\n}',
   'Nella classe `Sicuro` completa `numeroOZero(String testo)`: il numero, oppure 0 se il testo non è valido.',
   cls('Sicuro', 'static int numeroOZero(String testo) {\n    try {\n        return Integer.parseInt(testo.strip());\n    } catch (NumberFormatException e) {\n        return 0;\n    }\n}'),
   'eq("valido", Sicuro.numeroOZero("42"), 42);\neq("spazi", Sicuro.numeroOZero(" 7 "), 7);\neq("non valido", Sicuro.numeroOZero("abc"), 0);',
   ['`Integer.parseInt` lancia `NumberFormatException`.', 'Nel `catch`, `return 0;`'], start=stub('Sicuro', [('int numeroOZero(String testo)', 'Integer.parseInt(testo)')])),
 L('06-throw', 'Lanciare le tue eccezioni',
   """Con `throw` si lancia un'eccezione. Le tue eccezioni sono classi che estendono `RuntimeException` (o `Exception`):

```java
class ManaFinito extends RuntimeException {
    ManaFinito(String msg) { super(msg); }
}

if (costo > mana) throw new ManaFinito("mana insufficiente");
```""",
   'try {\n    throw new IllegalArgumentException("età negativa");\n} catch (IllegalArgumentException e) {\n    System.out.println(e.getMessage());\n}',
   'Crea l\'eccezione `SaldoInsufficiente` (estende `RuntimeException`, con un costruttore che riceve il messaggio) e la classe `Banca` con `static int preleva(int saldo, int importo)`: il nuovo saldo, oppure lancia `SaldoInsufficiente("saldo insufficiente")`.',
   'class SaldoInsufficiente extends RuntimeException {\n    SaldoInsufficiente(String msg) {\n        super(msg);\n    }\n}\n\nclass Banca {\n    static int preleva(int saldo, int importo) {\n        if (importo > saldo) throw new SaldoInsufficiente("saldo insufficiente");\n        return saldo - importo;\n    }\n}\n',
   'eq("prelievo", Banca.preleva(100, 30), 70);\nString msg = null;\ntry {\n    Banca.preleva(10, 50);\n} catch (SaldoInsufficiente e) {\n    msg = e.getMessage();\n}\neq("errore", msg, "saldo insufficiente");',
   ['`class SaldoInsufficiente extends RuntimeException { ... super(msg); ... }`', '`throw new SaldoInsufficiente("saldo insufficiente");`'], start='// scrivi qui l\'eccezione e la classe Banca\n'),
], B('Boss: lo zoo polimorfico', 'Nello zoo ogni animale fa a modo suo.', [
   ('Crea la classe astratta `Animale` (campo `nome`, costruttore, `abstract String verso()`, `String presentati()` → `"NOME fa VERSO"`) e le figlie `Gatto` (`"miao"`) e `Cane` (`"bau"`).', 'eq("gatto", new Gatto("Micio").presentati(), "Micio fa miao");\nAnimale a = new Cane("Fido");\neq("cane", a.verso(), "bau");', ['Le figlie chiamano `super(nome)`.', '`presentati` usa `verso()`.']),
   ('Crea l\'eccezione `AnimaleSconosciuto` (estende `RuntimeException`) e la classe `Zoo` con `static Animale crea(String tipo, String nome)`: `"gatto"` o `"cane"`, altrimenti lancia `AnimaleSconosciuto`.', 'eq("crea", Zoo.crea("gatto", "Tom").presentati(), "Tom fa miao");\nboolean preso = false;\ntry {\n    Zoo.crea("pesce", "Nemo");\n} catch (AnimaleSconosciuto e) {\n    preso = true;\n}\ncheck("sconosciuto", preso, "per un tipo sconosciuto serve AnimaleSconosciuto");', ['Uno `switch` con `default -> throw new AnimaleSconosciuto(...)`.', 'Il costruttore dell\'eccezione chiama `super(msg)`.']),
   ('Aggiungi a `Zoo` `static List<Animale> creaTutti(List<String> tipi)`: crea gli animali (nomi `"A1"`, `"A2"`…, numerati solo quelli validi) saltando i tipi sconosciuti.', 'List<Animale> z = Zoo.creaTutti(List.of("gatto", "pesce", "cane"));\neq("quanti", z.size(), 2);\neq("secondo", z.get(1).presentati(), "A2 fa bau");', ['Un `try`/`catch` dentro il ciclo.', 'Il nome usa la dimensione della lista + 1.']),
 ], 'import java.util.*;\n\nabstract class Animale {\n    String nome;\n\n    Animale(String nome) {\n        this.nome = nome;\n    }\n\n    abstract String verso();\n\n    String presentati() {\n        return nome + " fa " + verso();\n    }\n}\n\nclass Gatto extends Animale {\n    Gatto(String nome) { super(nome); }\n\n    @Override\n    String verso() { return "miao"; }\n}\n\nclass Cane extends Animale {\n    Cane(String nome) { super(nome); }\n\n    @Override\n    String verso() { return "bau"; }\n}\n\nclass AnimaleSconosciuto extends RuntimeException {\n    AnimaleSconosciuto(String msg) { super(msg); }\n}\n\nclass Zoo {\n    static Animale crea(String tipo, String nome) {\n        return switch (tipo) {\n            case "gatto" -> new Gatto(nome);\n            case "cane" -> new Cane(nome);\n            default -> throw new AnimaleSconosciuto(tipo);\n        };\n    }\n\n    static List<Animale> creaTutti(List<String> tipi) {\n        List<Animale> r = new ArrayList<>();\n        for (String t : tipi) {\n            try {\n                r.add(crea(t, "A" + (r.size() + 1)));\n            } catch (AnimaleSconosciuto e) {\n                // saltato\n            }\n        }\n        return r;\n    }\n}\n',
   'import java.util.*;\n\n// scrivi qui le classi\n'))

# ------------------------------------------------------------ 10
sec('Java moderno', 'enum, generics, lambda, stream, Optional', [
 L('01-enum', 'Costanti con nome: enum',
   """Un `enum` è un tipo con un numero fisso di valori. Può avere campi e metodi; `values()` li elenca e `ordinal()` dà la posizione:

```java
enum Direzione { NORD, EST, SUD, OVEST }

Direzione d = Direzione.EST;
Direzione.values()[(d.ordinal() + 1) % 4]   // SUD
```""",
   'enum Semaforo { ROSSO, GIALLO, VERDE }\nSystem.out.println(Semaforo.VERDE.ordinal());',
   'Crea `enum Direzione { NORD, EST, SUD, OVEST }` con i metodi `Direzione destra()` e `Direzione opposta()`.',
   'enum Direzione {\n    NORD, EST, SUD, OVEST;\n\n    Direzione destra() {\n        return values()[(ordinal() + 1) % 4];\n    }\n\n    Direzione opposta() {\n        return values()[(ordinal() + 2) % 4];\n    }\n}\n',
   'eq("nord → est", Direzione.NORD.destra(), Direzione.EST);\neq("ovest → nord", Direzione.OVEST.destra(), Direzione.NORD);\neq("opposta", Direzione.EST.opposta(), Direzione.OVEST);',
   ['Dopo l\'elenco dei valori serve un `;` prima dei metodi.', '`values()[(ordinal() + 1) % 4]`'], start='enum Direzione {\n    NORD, EST, SUD, OVEST;\n\n    // scrivi qui i metodi\n}\n'),
 L('02-generics', 'Generics',
   """I **generics** rendono una classe o un metodo valido per qualsiasi tipo, indicato tra `< >` (come `List<String>`):

```java
class Scatola<T> {
    private T contenuto;
    Scatola(T c) { contenuto = c; }
    T apri() { return contenuto; }
}

static <T> T primo(List<T> v) { return v.get(0); }
```""",
   'class Coppia<A, B> {\n    A primo;\n    B secondo;\n    Coppia(A a, B b) { primo = a; secondo = b; }\n}',
   'Crea la classe generica `Pila<T>` con `void metti(T x)`, `T togli()` (l\'ultimo messo), `boolean vuota()` e `int quanti()`, usando una `ArrayList` privata.',
   'import java.util.*;\n\nclass Pila<T> {\n    private final List<T> dati = new ArrayList<>();\n\n    void metti(T x) {\n        dati.add(x);\n    }\n\n    T togli() {\n        return dati.remove(dati.size() - 1);\n    }\n\n    boolean vuota() {\n        return dati.isEmpty();\n    }\n\n    int quanti() {\n        return dati.size();\n    }\n}\n',
   'Pila<Integer> p = new Pila<>();\np.metti(1);\np.metti(2);\np.metti(3);\neq("quanti", p.quanti(), 3);\neq("ultimo", p.togli(), 3);\nPila<String> s = new Pila<>();\ns.metti("a");\neq("string", s.togli(), "a");\neq("vuota", s.vuota(), true);',
   ['`class Pila<T> { private final List<T> dati = new ArrayList<>(); ... }`', '`dati.remove(dati.size() - 1)` toglie e restituisce l\'ultimo.'], start='import java.util.*;\n\nclass Pila<T> {\n    // scrivi qui\n}\n'),
 L('03-lambda', 'Lambda',
   """Una **lambda** è una funzione scritta al volo: `x -> x * 2`. Si usa dove serve un'**interfaccia funzionale** (con un solo metodo), come `Function`, `Predicate` o `Comparator`:

```java
Function<Integer, Integer> doppio = x -> x * 2;
doppio.apply(5);    // 10
Predicate<String> lunga = s -> s.length() > 5;
parole.sort((a, b) -> a.length() - b.length());
```""",
   'Function<Integer, Integer> quadrato = x -> x * x;\nSystem.out.println(quadrato.apply(9));',
   'Nella classe `Lambda` completa `perLunghezza(List<String> v)` (una copia ordinata per lunghezza e, a parità, alfabetica, usando `Comparator.comparing(String::length).thenComparing(...)` o una lambda) e `moltiplicatore(int k)` che restituisce una `Function<Integer, Integer>`.',
   cls('Lambda', 'static List<String> perLunghezza(List<String> v) {\n    List<String> r = new ArrayList<>(v);\n    r.sort(Comparator.comparing(String::length).thenComparing(Comparator.naturalOrder()));\n    return r;\n}\n\nstatic Function<Integer, Integer> moltiplicatore(int k) {\n    return x -> x * k;\n}', 'import java.util.*;\nimport java.util.function.*;\n\n'),
   'eq("ordinate", Lambda.perLunghezza(List.of("orco", "re", "elfo", "su")), List.of("re", "su", "elfo", "orco"));\neq("triplo", Lambda.moltiplicatore(3).apply(5), 15);',
   ['Copia la lista prima di ordinarla.', '`return x -> x * k;`'], start=stub('Lambda', [('List<String> perLunghezza(List<String> v)', 'v'), ('Function<Integer, Integer> moltiplicatore(int k)', 'null')], 'import java.util.*;\nimport java.util.function.*;\n\n')),
 L('04-stream', 'Stream: filtrare e trasformare',
   """Gli **stream** elaborano una collezione come in una catena di montaggio:

```java
List<Integer> quadratiPari = numeri.stream()
    .filter(n -> n % 2 == 0)      // tiene i pari
    .map(n -> n * n)              // li trasforma
    .toList();                    // raccoglie

int somma = numeri.stream().mapToInt(n -> n).sum();
long quanti = parole.stream().filter(p -> p.length() > 3).count();
```""",
   'List<Integer> v = List.of(1, 2, 3, 4);\nSystem.out.println(v.stream().filter(x -> x > 2).toList());',
   'Nella classe `Flussi` completa `lunghezzeLunghe(List<String> parole)` (le lunghezze delle parole con più di 3 lettere) e `sommaQuadrati(List<Integer> v)`, usando gli stream.',
   cls('Flussi', 'static List<Integer> lunghezzeLunghe(List<String> parole) {\n    return parole.stream().filter(p -> p.length() > 3).map(String::length).toList();\n}\n\nstatic int sommaQuadrati(List<Integer> v) {\n    return v.stream().mapToInt(x -> x * x).sum();\n}', UT),
   'eq("lunghe", Flussi.lunghezzeLunghe(List.of("re", "drago", "elfo", "su")), List.of(5, 4));\neq("quadrati", Flussi.sommaQuadrati(List.of(1, 2, 3)), 14);\neq("vuota", Flussi.sommaQuadrati(List.of()), 0);',
   ['`.filter(...)` poi `.map(String::length)` poi `.toList()`.', '`mapToInt(x -> x * x).sum()`'], start=stub('Flussi', [('List<Integer> lunghezzeLunghe(List<String> parole)', 'null'), ('int sommaQuadrati(List<Integer> v)', '-1')], UT)),
 L('05-collectors', 'Raggruppare con Collectors',
   """`collect` con i `Collectors` raccoglie in forme diverse:

```java
import java.util.stream.*;

Map<Integer, List<String>> perLung = parole.stream()
    .collect(Collectors.groupingBy(String::length));
Map<String, Long> conti = parole.stream()
    .collect(Collectors.groupingBy(p -> p, Collectors.counting()));
String unite = parole.stream().collect(Collectors.joining(", "));
```""",
   'System.out.println(Stream.of("a", "b", "c").collect(Collectors.joining("-")));',
   'Nella classe `Flussi` completa `perIniziale(List<String> nomi)` → `Map<Character, List<String>>` con `groupingBy`, e `elenco(List<String> v)` che unisce gli elementi **ordinati** con `", "`.',
   cls('Flussi', 'static Map<Character, List<String>> perIniziale(List<String> nomi) {\n    return nomi.stream().collect(Collectors.groupingBy(n -> n.charAt(0)));\n}\n\nstatic String elenco(List<String> v) {\n    return v.stream().sorted().collect(Collectors.joining(", "));\n}', 'import java.util.*;\nimport java.util.stream.*;\n\n'),
   'Map<Character, List<String>> g = Flussi.perIniziale(List.of("Ada", "Bob", "Alan"));\neq("A", g.get(\'A\'), List.of("Ada", "Alan"));\neq("B", g.get(\'B\'), List.of("Bob"));\neq("elenco", Flussi.elenco(List.of("mappa", "arco", "corda")), "arco, corda, mappa");',
   ['`Collectors.groupingBy(n -> n.charAt(0))`', '`.sorted().collect(Collectors.joining(", "))`'], start=stub('Flussi', [('Map<Character, List<String>> perIniziale(List<String> nomi)', 'null'), ('String elenco(List<String> v)', '""')], 'import java.util.*;\nimport java.util.stream.*;\n\n')),
 L('06-optional', 'Forse un valore: Optional',
   """`Optional<T>` contiene un valore **oppure niente**: è il modo moderno di evitare `null`. Molti stream lo restituiscono (`findFirst`, `max`…).

```java
Optional<String> o = parole.stream().filter(p -> p.startsWith("z")).findFirst();
o.isPresent()          // c'è?
o.orElse("nessuna")    // il valore o una riserva
Optional.empty()       // vuoto
Optional.of(x)         // pieno
```""",
   'Optional<Integer> o = List.of(3, 9, 2).stream().max(Integer::compare);\nSystem.out.println(o.orElse(-1));',
   'Nella classe `Ricerca` completa `primoNegativo(List<Integer> v)` → `Optional<Integer>` e `nomePiuLungo(List<String> v)` → `Optional<String>` (con `max` e `Comparator.comparing(String::length)`).',
   cls('Ricerca', 'static Optional<Integer> primoNegativo(List<Integer> v) {\n    return v.stream().filter(x -> x < 0).findFirst();\n}\n\nstatic Optional<String> nomePiuLungo(List<String> v) {\n    return v.stream().max(Comparator.comparing(String::length));\n}', UT),
   'eq("trovato", Ricerca.primoNegativo(List.of(3, -2, 5, -7)), Optional.of(-2));\neq("vuoto", Ricerca.primoNegativo(List.of(1, 2)), Optional.empty());\neq("più lungo", Ricerca.nomePiuLungo(List.of("re", "drago", "elfo")).orElse(""), "drago");\ncheck("lista vuota", Ricerca.nomePiuLungo(List.of()).isEmpty(), "con la lista vuota serve Optional.empty()");',
   ['`.filter(x -> x < 0).findFirst()`', '`.max(Comparator.comparing(String::length))`'], start=stub('Ricerca', [('Optional<Integer> primoNegativo(List<Integer> v)', 'null'), ('Optional<String> nomePiuLungo(List<String> v)', 'null')], UT)),
], B('Boss: il Re della JVM', 'L\'ultimo boss di Java usa tutto il linguaggio moderno.', [
   ('Crea il record `Giocatore(String nome, int punti)` e la classe `Torneo` con `static List<String> classifica(List<Giocatore> v)`: i nomi per punti decrescenti (a parità, alfabetico), usando uno stream.', 'eq("classifica", Torneo.classifica(List.of(new Giocatore("Bob", 5), new Giocatore("Zoe", 9), new Giocatore("Ada", 9))), List.of("Ada", "Zoe", "Bob"));', ['`.sorted(Comparator.comparing(Giocatore::punti).reversed().thenComparing(Giocatore::nome))`', 'Poi `.map(Giocatore::nome).toList()`.']),
   ('Aggiungi `static Optional<Giocatore> migliore(List<Giocatore> v)` e `static double media(List<Giocatore> v)` (0 se vuota).', 'eq("migliore", Torneo.migliore(List.of(new Giocatore("Bob", 5), new Giocatore("Ada", 9))).map(Giocatore::nome).orElse(""), "Ada");\ncheck("vuoto", Torneo.migliore(List.of()).isEmpty(), "con la lista vuota serve Optional.empty()");\neq("media", Torneo.media(List.of(new Giocatore("a", 4), new Giocatore("b", 6))), 5.0);\neq("media vuota", Torneo.media(List.of()), 0.0);', ['`.max(Comparator.comparing(Giocatore::punti))`', '`.mapToInt(Giocatore::punti).average().orElse(0)`']),
   ('Aggiungi `static Map<Boolean, List<String>> promossi(List<Giocatore> v, int soglia)`: con `Collectors.partitioningBy` divide i nomi in chi ha almeno la soglia (`true`) e chi no (`false`).', 'Map<Boolean, List<String>> m = Torneo.promossi(List.of(new Giocatore("Ada", 9), new Giocatore("Bob", 3), new Giocatore("Cid", 6)), 6);\neq("promossi", m.get(true), List.of("Ada", "Cid"));\neq("bocciati", m.get(false), List.of("Bob"));', ['`Collectors.partitioningBy(g -> g.punti() >= soglia, Collectors.mapping(Giocatore::nome, Collectors.toList()))`', 'L\'ordine resta quello originale.']),
 ], 'import java.util.*;\nimport java.util.stream.*;\n\nrecord Giocatore(String nome, int punti) {}\n\nclass Torneo {\n    static List<String> classifica(List<Giocatore> v) {\n        return v.stream()\n            .sorted(Comparator.comparing(Giocatore::punti).reversed().thenComparing(Giocatore::nome))\n            .map(Giocatore::nome)\n            .toList();\n    }\n\n    static Optional<Giocatore> migliore(List<Giocatore> v) {\n        return v.stream().max(Comparator.comparing(Giocatore::punti));\n    }\n\n    static double media(List<Giocatore> v) {\n        return v.stream().mapToInt(Giocatore::punti).average().orElse(0);\n    }\n\n    static Map<Boolean, List<String>> promossi(List<Giocatore> v, int soglia) {\n        return v.stream().collect(Collectors.partitioningBy(g -> g.punti() >= soglia, Collectors.mapping(Giocatore::nome, Collectors.toList())));\n    }\n}\n',
   'import java.util.*;\nimport java.util.stream.*;\n\n// scrivi qui il record Giocatore e la classe Torneo\n'))
