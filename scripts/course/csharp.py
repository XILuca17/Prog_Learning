# Corso di C#: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'csharp'
S = []


def ind(code, n=1):
    return '\n'.join(('    ' * n + l) if l else '' for l in code.split('\n'))


def cls(name, body, pre=''):
    """Una classe con metodi public static (i test stanno in un'altra classe)."""
    return f'{pre}class {name}\n{{\n{ind(body)}\n}}\n'


def stub(name, sigs, pre=''):
    body = '\n\n'.join(f'public static {s}\n{{\n    // scrivi qui\n' + (f'    return {z};\n' if z else '') + '}' for s, z in sigs)
    return cls(name, body, pre)


COMMENT = '// scrivi qui'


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


def ps(s):
    return f'public static {s}'


# ------------------------------------------------------------ 1
sec('Primi passi', 'WriteLine, variabili e tipi, divisione e cast, interpolazione, const', [
 O('01-writeline', 'Il primo programma',
   """In C# moderno si può scrivere il codice direttamente, senza dichiarare classi. Per stampare una riga si usa `Console.WriteLine`:

```csharp
Console.WriteLine("Ciao!");
Console.WriteLine(3 * 7);
```

Ogni istruzione finisce con `;`.""",
   'Console.WriteLine("Benvenuto in PixelCode");',
   'Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice, unendolo al testo con `+`).',
   'Console.WriteLine("Ciao, mondo!");\nConsole.WriteLine("Il risultato è " + 3 * 7);',
   'Ciao, mondo!\nIl risultato è 21',
   ['`Console.WriteLine("Il risultato è " + 3 * 7);`', 'Il `+` tra testo e numero unisce.']),
 O('02-variabili', 'Variabili e tipi',
   """Ogni variabile ha un **tipo**: `int` (interi), `double` (con la virgola), `bool`, `char`, `string`. Con `var` il compilatore lo deduce da solo.

```csharp
int vite = 3;
double prezzo = 2.5;
string nome = "Ada";
var oro = 50;      // int
vite -= 1;
```""",
   'int oro = 50;\noro += 10;\nConsole.WriteLine("Oro: " + oro);',
   'Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.',
   'int monete = 20;\nmonete += 15;\nmonete *= 2;\nConsole.WriteLine("Monete: " + monete);',
   'Monete: 70',
   ['`int monete = 20;` poi `monete += 15;` e `monete *= 2;`', '`Console.WriteLine("Monete: " + monete);`']),
 L('03-divisione', 'Divisione intera e cast',
   """Tra due `int`, `/` è una divisione **intera** e `%` dà il resto. Per i decimali serve un `double`: si converte con un **cast** `(double)`.

Per farlo controllare dal gioco, scriverai dei **metodi** `public static` dentro una classe; si chiamano con `Classe.Metodo(...)`:

```csharp
class Conti
{
    public static double Media(int a, int b)
    {
        return (double)(a + b) / 2;
    }
}
```""",
   'Console.WriteLine(17 / 5);     // 3\nConsole.WriteLine(17 % 5);     // 2\nConsole.WriteLine(17 / 5.0);   // 3.4',
   'Nella classe `Conti` completa `MinutiAvanzati(int totale)` (i minuti che restano tolte le ore piene) e `Media(int a, int b)` (con la virgola).',
   cls('Conti', 'public static int MinutiAvanzati(int totale)\n{\n    return totale % 60;\n}\n\npublic static double Media(int a, int b)\n{\n    return (double)(a + b) / 2;\n}'),
   'eq("135 minuti", Conti.MinutiAvanzati(135), 15);\neq("60 minuti", Conti.MinutiAvanzati(60), 0);\neq("media 3 e 4", Conti.Media(3, 4), 3.5);',
   ['`totale % 60`', '`(double)(a + b) / 2`'], start=stub('Conti', [('int MinutiAvanzati(int totale)', '-1'), ('double Media(int a, int b)', '0')])),
 L('04-interpolazione', 'Testo: interpolazione',
   """Con il `$` davanti alle virgolette si mettono valori dentro il testo tra `{ }`. Dopo i `:` si può dare un formato, ad esempio `F2` per due decimali:

```csharp
string nome = "Ada";
int lv = 7;
$"{nome} lv{lv}"            // "Ada lv7"
$"{2.5:F2}"                 // "2.50"
```""",
   'string nome = "Luna";\nConsole.WriteLine($"{nome} ha {nome.Length} lettere");',
   'Nella classe `Schede` completa `Scheda(string nome, int livello, double oro)` → ad esempio `"Luna lv4 - 12.50 oro"`.',
   cls('Schede', 'public static string Scheda(string nome, int livello, double oro)\n{\n    return $"{nome} lv{livello} - {oro.ToString("F2", System.Globalization.CultureInfo.InvariantCulture)} oro";\n}'),
   'eq("Luna", Schede.Scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro");\neq("Bob", Schede.Scheda("Bob", 10, 3), "Bob lv10 - 3.00 oro");',
   ['`$"{nome} lv{livello} - {oro:F2} oro"`', 'Se sul tuo computer esce la virgola al posto del punto, usa `oro.ToString("F2", System.Globalization.CultureInfo.InvariantCulture)`.'], start=stub('Schede', [('string Scheda(string nome, int livello, double oro)', '""')])),
 L('05-const', 'Costanti: const',
   """Una costante `const` non può più cambiare. Si scrive con il nome in `PascalCase`:

```csharp
class Gioco
{
    public const int VitaMassima = 100;
}
```""",
   'const double Pi = 3.14159;\nConsole.WriteLine(2 * Pi);',
   'Nella classe `Tempo` dichiara `public const int SecondiOra = 3600;` e completa `Secondi(int ore, int minuti)` usandola.',
   cls('Tempo', 'public const int SecondiOra = 3600;\n\npublic static int Secondi(int ore, int minuti)\n{\n    return ore * SecondiOra + minuti * 60;\n}'),
   'eq("costante", Tempo.SecondiOra, 3600);\neq("1h30", Tempo.Secondi(1, 30), 5400);\neq("0h1", Tempo.Secondi(0, 1), 60);',
   ['`public const int SecondiOra = 3600;` dentro la classe.', 'Un minuto sono 60 secondi.'], start=stub('Tempo', [('int Secondi(int ore, int minuti)', '0')])),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera; `Write` non va a capo; `+` tra testo e numeri si legge **da sinistra**: `"a" + 1 + 2` è `"a12"`, ma `1 + 2 + "a"` è `"3a"`. I `bool` si stampano `True` e `False`.',
   'Console.Write("a");\nConsole.WriteLine("b");',
   'int x = 7, y = 2;\nConsole.WriteLine(x / y);\nConsole.WriteLine(x % y);\nConsole.WriteLine("r" + x + y);\nConsole.WriteLine(x + y + "r");\nConsole.WriteLine(x > y);\nConsole.Write("A");\nConsole.WriteLine("B");',
   ['`"r" + 7 + 2` diventa `"r72"`.', '`7 + 2 + "r"` diventa `"9r"`.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Nella classe `Negozio` scrivi `public static int Totale(int prezzo, int quantita)`.', 'eq("totale", Negozio.Totale(12, 5), 60);', ['`return prezzo * quantita;`', 'Il metodo è `public static`.']),
   ('Aggiungi `Scontato(int prezzo, int sconto)` che restituisce un `double` (sconto in percentuale).', 'eq("20%", Negozio.Scontato(50, 20), 40.0);\neq("15%", Negozio.Scontato(10, 15), 8.5);', ['`prezzo * (100 - sconto) / 100.0`', '`100.0` dà la virgola.']),
   ('Aggiungi `Scontrino(int quantita, int prezzo)` → `"5 pozioni x 12 = 60"`.', 'eq("scontrino", Negozio.Scontrino(5, 12), "5 pozioni x 12 = 60");', ['Usa l\'interpolazione.', 'Riusa `Totale`.']),
 ], cls('Negozio', 'public static int Totale(int prezzo, int quantita)\n{\n    return prezzo * quantita;\n}\n\npublic static double Scontato(int prezzo, int sconto)\n{\n    return prezzo * (100 - sconto) / 100.0;\n}\n\npublic static string Scontrino(int quantita, int prezzo)\n{\n    return $"{quantita} pozioni x {prezzo} = {Totale(prezzo, quantita)}";\n}'),
   cls('Negozio', '// scrivi qui i metodi public static')))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'bool, if, else if, && || !, ternario, switch', [
 L('01-bool', 'Vero o falso: bool',
   """I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `bool`: `true` o `false`.

```csharp
int vite = 0;
bool sconfitto = vite == 0;   // true
```""",
   'Console.WriteLine(5 > 3);   // True',
   'Nella classe `Regole` completa `Sconfitto(int vite)`: vero se le vite sono 0 o meno.',
   cls('Regole', 'public static bool Sconfitto(int vite)\n{\n    return vite <= 0;\n}'),
   'eq("0 vite", Regole.Sconfitto(0), true);\neq("3 vite", Regole.Sconfitto(3), false);\neq("-1", Regole.Sconfitto(-1), true);',
   ['`return vite <= 0;`', 'Il confronto è già un `bool`.'], start=stub('Regole', [('bool Sconfitto(int vite)', 'false')])),
 L('02-if', 'Se... altrimenti: if ed else',
   """```csharp
if (punti >= 100)
{
    Console.WriteLine("Superato!");
}
else
{
    Console.WriteLine("Riprova");
}
```""",
   'int eta = 15;\nif (eta >= 18) Console.WriteLine("maggiorenne");\nelse Console.WriteLine("minorenne");',
   'Nella classe `Regole` completa `Segno(int n)`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.',
   cls('Regole', 'public static string Segno(int n)\n{\n    if (n > 0)\n    {\n        return "positivo";\n    }\n    else\n    {\n        return "non positivo";\n    }\n}'),
   'eq("5", Regole.Segno(5), "positivo");\neq("-2", Regole.Segno(-2), "non positivo");\neq("0", Regole.Segno(0), "non positivo");',
   ['La condizione è `n > 0`.', 'Un `return` per ramo.'], start=stub('Regole', [('string Segno(int n)', '""')])),
 L('03-else-if', 'Più casi: else if',
   """```csharp
if (voto >= 9) return "ottimo";
else if (voto >= 6) return "sufficiente";
return "insufficiente";
```""",
   'int t = 18;\nif (t > 25) Console.WriteLine("caldo");\nelse if (t > 15) Console.WriteLine("mite");\nelse Console.WriteLine("freddo");',
   'Nella classe `Regole` completa `Rango(int punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   cls('Regole', 'public static string Rango(int punti)\n{\n    if (punti >= 90) return "oro";\n    else if (punti >= 70) return "argento";\n    else if (punti >= 50) return "bronzo";\n    return "nessuno";\n}'),
   'eq("95", Regole.Rango(95), "oro");\neq("70", Regole.Rango(70), "argento");\neq("55", Regole.Rango(55), "bronzo");\neq("10", Regole.Rango(10), "nessuno");',
   ['Parti dalla soglia più alta.', 'L\'ultimo `return` copre il resto.'], start=stub('Regole', [('string Rango(int punti)', '""')])),
 L('04-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non):

```csharp
if (eta >= 12 && biglietto) { ... }
if (!piove) { ... }
```""",
   'bool pioggia = false;\nConsole.WriteLine(!pioggia);',
   'Nella classe `Regole` completa `PuoEntrare(int eta, bool biglietto)`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   cls('Regole', 'public static bool PuoEntrare(int eta, bool biglietto)\n{\n    return (eta >= 12 && biglietto) || eta >= 65;\n}'),
   'eq("ragazzo con biglietto", Regole.PuoEntrare(14, true), true);\neq("ragazzo senza", Regole.PuoEntrare(14, false), false);\neq("bambino", Regole.PuoEntrare(8, true), false);\neq("anziano", Regole.PuoEntrare(70, false), true);',
   ['Due casi uniti da `||`.', 'Restituisci direttamente l\'espressione.'], start=stub('Regole', [('bool PuoEntrare(int eta, bool biglietto)', 'false')])),
 L('05-ternario', 'L\'operatore ternario',
   """`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`:

```csharp
int max = a > b ? a : b;
string s = n % 2 == 0 ? "pari" : "dispari";
```""",
   'int n = 7;\nConsole.WriteLine(n % 2 == 0 ? "pari" : "dispari");',
   'Nella classe `Regole` completa `Massimo3(int a, int b, int c)` con l\'operatore ternario.',
   cls('Regole', 'public static int Massimo3(int a, int b, int c)\n{\n    int m = a > b ? a : b;\n    return m > c ? m : c;\n}'),
   'eq("in mezzo", Regole.Massimo3(3, 9, 4), 9);\neq("ultimo", Regole.Massimo3(1, 2, 3), 3);\neq("primo", Regole.Massimo3(5, 5, -1), 5);',
   ['Prima il massimo tra `a` e `b`.', 'Poi confrontalo con `c`.'], start=stub('Regole', [('int Massimo3(int a, int b, int c)', '0')])),
 L('06-switch', 'Scegliere tra tanti: switch',
   """L'**espressione switch** sceglie un valore in base ai casi; `_` è il caso "tutto il resto":

```csharp
string tipo = giorno switch
{
    6 or 7 => "weekend",
    1 => "lunedì",
    _ => "feriale",
};
```

Funziona anche con le `string`.""",
   'int voto = 7;\nstring g = voto switch\n{\n    9 or 10 => "ottimo",\n    >= 6 => "buono",\n    _ => "da rifare",\n};\nConsole.WriteLine(g);',
   'Nella classe `Regole` completa `Valore(string rarita)` con un\'espressione `switch`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.',
   cls('Regole', 'public static int Valore(string rarita)\n{\n    return rarita switch\n    {\n        "comune" => 1,\n        "raro" => 5,\n        "epico" or "leggendario" => 20,\n        _ => 0,\n    };\n}'),
   'eq("comune", Regole.Valore("comune"), 1);\neq("raro", Regole.Valore("raro"), 5);\neq("leggendario", Regole.Valore("leggendario"), 20);\neq("altro", Regole.Valore("boh"), 0);',
   ['`return rarita switch { ... };`', 'Più valori nello stesso caso con `or`.'], start=stub('Regole', [('int Valore(string rarita)', '-1')])),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Nella classe `Ponte` scrivi `Pedaggio(int eta)`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq("bambino", Ponte.Pedaggio(6), 0);\neq("adulto", Ponte.Pedaggio(30), 5);\neq("10 anni", Ponte.Pedaggio(10), 5);\neq("anziano", Ponte.Pedaggio(70), 2);', ['Una catena di `if` / `else if`.', 'Attenzione ai confini.']),
   ('Aggiungi `PuoPassare(int eta, int monete)` (un `bool`).', 'eq("bastano", Ponte.PuoPassare(30, 5), true);\neq("non bastano", Ponte.PuoPassare(30, 4), false);', ['`return monete >= Pedaggio(eta);`', 'Riusa `Pedaggio`.']),
   ('Aggiungi `Messaggio(int eta, int monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.', 'eq("passa", Ponte.Messaggio(30, 9), "Passa pure");\neq("mancano", Ponte.Messaggio(30, 2), "Ti mancano 3 monete");', ['Un ternario con `PuoPassare`.', '`$"Ti mancano {Pedaggio(eta) - monete} monete"`']),
 ], cls('Ponte', 'public static int Pedaggio(int eta)\n{\n    if (eta < 10) return 0;\n    else if (eta >= 65) return 2;\n    return 5;\n}\n\npublic static bool PuoPassare(int eta, int monete)\n{\n    return monete >= Pedaggio(eta);\n}\n\npublic static string Messaggio(int eta, int monete)\n{\n    return PuoPassare(eta, monete) ? "Passa pure" : $"Ti mancano {Pedaggio(eta) - monete} monete";\n}'),
   cls('Ponte', '// scrivi qui i metodi public static')))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for, accumulatori, while, do-while, break e continue, annidati', [
 O('01-for', 'Il ciclo for',
   """```csharp
for (int i = 0; i < 3; i++)
{
    Console.WriteLine("giro " + i);
}
```""",
   'for (int i = 1; i <= 3; i++) Console.WriteLine(i * 10);',
   'Stampa i numeri da 1 a 5, uno per riga.',
   'for (int i = 1; i <= 5; i++)\n{\n    Console.WriteLine(i);\n}',
   '1\n2\n3\n4\n5',
   ['`for (int i = 1; i <= 5; i++)`', '`Console.WriteLine(i);`']),
 L('02-accumulatore', 'Accumulare un risultato',
   """```csharp
int totale = 0;
for (int i = 1; i <= 3; i++) totale += i;   // 6
```""",
   'long p = 1;\nfor (int i = 1; i <= 10; i++) p *= i;\nConsole.WriteLine(p);',
   'Nella classe `Cicli` completa `SommaPari(int n)`: la somma dei pari da 2 a n.',
   cls('Cicli', 'public static int SommaPari(int n)\n{\n    int totale = 0;\n    for (int i = 2; i <= n; i += 2) totale += i;\n    return totale;\n}'),
   'eq("fino a 10", Cicli.SommaPari(10), 30);\neq("fino a 7", Cicli.SommaPari(7), 12);\neq("fino a 1", Cicli.SommaPari(1), 0);',
   ['Parti da `totale = 0` e da `i = 2`.', 'Il passo è `i += 2`.'], start=stub('Cicli', [('int SommaPari(int n)', '-1')])),
 L('03-while', 'Finché è vero: while',
   """```csharp
int n = 1;
while (n < 100) n *= 2;
```""",
   'int vite = 3;\nwhile (vite > 0)\n{\n    Console.WriteLine(vite);\n    vite--;\n}',
   'Nella classe `Cicli` completa `AnniPerRaddoppio(double soldi)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?',
   cls('Cicli', 'public static int AnniPerRaddoppio(double soldi)\n{\n    double obiettivo = soldi * 2;\n    int anni = 0;\n    while (soldi < obiettivo)\n    {\n        soldi *= 1.1;\n        anni++;\n    }\n    return anni;\n}'),
   'eq("da 100", Cicli.AnniPerRaddoppio(100), 8);\neq("da 1", Cicli.AnniPerRaddoppio(1), 8);',
   ['Salva l\'obiettivo prima del ciclo.', '`while (soldi < obiettivo)`'], start=stub('Cicli', [('int AnniPerRaddoppio(double soldi)', '0')])),
 L('04-do-while', 'Almeno una volta: do-while',
   """`do { ... } while (condizione);` esegue il blocco **almeno una volta**:

```csharp
int n = 0;
do
{
    n++;
} while (n < 3);
```""",
   'int x = 10;\ndo\n{\n    Console.WriteLine("eseguito");\n} while (x < 5);',
   'Nella classe `Cicli` completa `SommaCifre(int n)` con un `do-while` (per 0 dà 0).',
   cls('Cicli', 'public static int SommaCifre(int n)\n{\n    int s = 0;\n    do\n    {\n        s += n % 10;\n        n /= 10;\n    } while (n > 0);\n    return s;\n}'),
   'eq("2024", Cicli.SommaCifre(2024), 8);\neq("999", Cicli.SommaCifre(999), 27);\neq("0", Cicli.SommaCifre(0), 0);',
   ['`s += n % 10;` poi `n /= 10;`', 'Ricorda il `;` dopo il `while`.'], start=stub('Cicli', [('int SommaCifre(int n)', '-1')])),
 L('05-break-continue', 'break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro dopo""",
   'for (int i = 1; i <= 10; i++)\n{\n    if (i % 2 == 0) continue;\n    if (i > 7) break;\n    Console.Write(i + " ");\n}',
   'Nella classe `Cicli` completa `PrimoDivisore(int n)`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.',
   cls('Cicli', 'public static int PrimoDivisore(int n)\n{\n    int d;\n    for (d = 2; d < n; d++)\n    {\n        if (n % d == 0) break;\n    }\n    return d;\n}'),
   'eq("91", Cicli.PrimoDivisore(91), 7);\neq("primo", Cicli.PrimoDivisore(13), 13);\neq("pari", Cicli.PrimoDivisore(100), 2);',
   ['Dichiara `d` fuori dal `for`.', 'Appena `n % d == 0`, `break`.'], start=stub('Cicli', [('int PrimoDivisore(int n)', '0')])),
 O('06-annidati', 'Cicli annidati',
   """```csharp
for (int r = 1; r <= 2; r++)
{
    for (int c = 1; c <= 3; c++) Console.Write(r * c + " ");
    Console.WriteLine();
}
```""",
   'for (int i = 1; i <= 3; i++) Console.WriteLine(new string(\'*\', i));',
   'Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati**.',
   'for (int r = 4; r >= 1; r--)\n{\n    for (int c = 0; c < r; c++)\n    {\n        Console.Write("*");\n    }\n    Console.WriteLine();\n}',
   '****\n***\n**\n*',
   ['Il ciclo esterno scende da 4 a 1.', 'Quello interno stampa `*` con `Write` (senza a capo).']),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Nella classe `Torre` scrivi `Fattoriale(int n)` che restituisce un `long`.', 'eq("5!", Torre.Fattoriale(5), 120L);\neq("0!", Torre.Fattoriale(0), 1L);\neq("15!", Torre.Fattoriale(15), 1307674368000L);', ['Accumulatore `long r = 1;`', '`for (int i = 2; i <= n; i++)`']),
   ('Aggiungi `Scale(int piani)`: quante scale se ognuna sale 3 piani (con `while`).', 'eq("10 piani", Torre.Scale(10), 4);\neq("9 piani", Torre.Scale(9), 3);\neq("0", Torre.Scale(0), 0);', ['Due contatori.', '`while (saliti < piani)`']),
   ('Aggiungi `Primo(int n)` (un `bool`).', 'eq("2", Torre.Primo(2), true);\neq("97", Torre.Primo(97), true);\neq("91", Torre.Primo(91), false);\neq("1", Torre.Primo(1), false);', ['Minori di 2: falso.', 'Prova i divisori finché `d * d <= n`.']),
 ], cls('Torre', 'public static long Fattoriale(int n)\n{\n    long r = 1;\n    for (int i = 2; i <= n; i++) r *= i;\n    return r;\n}\n\npublic static int Scale(int piani)\n{\n    int saliti = 0, n = 0;\n    while (saliti < piani)\n    {\n        saliti += 3;\n        n++;\n    }\n    return n;\n}\n\npublic static bool Primo(int n)\n{\n    if (n < 2) return false;\n    for (int d = 2; d * d <= n; d++)\n    {\n        if (n % d == 0) return false;\n    }\n    return true;\n}'),
   cls('Torre', '// scrivi qui i metodi public static')))

# ------------------------------------------------------------ 4
sec('Metodi', 'metodi, overloading, parametri facoltativi, params, out, ricorsione', [
 L('01-metodi', 'Scrivere un metodo',
   """Un metodo dichiara il tipo del risultato (`void` se non restituisce niente), il nome e i parametri. Perché si possa usare da fuori dalla classe deve essere `public`:

```csharp
public static int Area(int b, int h)
{
    return b * h;
}
```

Per i metodi di una riga c'è anche la forma breve: `public static int Doppio(int n) => n * 2;`""",
   'static int Doppio(int n) => n * 2;',
   'Nella classe `Geo` scrivi `public static int Perimetro(int b, int h)`.',
   cls('Geo', 'public static int Perimetro(int b, int h)\n{\n    return 2 * (b + h);\n}'),
   'eq("3x4", Geo.Perimetro(3, 4), 14);\neq("1x1", Geo.Perimetro(1, 1), 4);',
   ['`public static int Perimetro(int b, int h) { ... }`', '`return 2 * (b + h);`'], start=cls('Geo', '// scrivi qui il metodo Perimetro')),
 L('02-overloading', 'Stesso nome, parametri diversi',
   """Più metodi possono avere lo **stesso nome** se i parametri sono diversi (*overloading*):

```csharp
public static int Doppio(int x) => x * 2;
public static string Doppio(string s) => s + s;
```""",
   'static double Area(double r) => 3.14 * r * r;\nstatic double Area(double b, double h) => b * h;',
   'Nella classe `Descr` scrivi tre metodi `Descrivi`: con un `int` → `"intero 5"`, con un `double` → `"decimale"`, con un `bool` → `"vero"` o `"falso"`.',
   cls('Descr', 'public static string Descrivi(int n) => "intero " + n;\n\npublic static string Descrivi(double d) => "decimale";\n\npublic static string Descrivi(bool b) => b ? "vero" : "falso";'),
   'eq("int", Descr.Descrivi(5), "intero 5");\neq("double", Descr.Descrivi(2.5), "decimale");\neq("bool", Descr.Descrivi(true), "vero");\neq("falso", Descr.Descrivi(false), "falso");',
   ['Tre metodi con lo stesso nome.', 'Il tipo del parametro li distingue.'], start=cls('Descr', '// scrivi qui i tre metodi Descrivi')),
 L('03-facoltativi', 'Parametri facoltativi e con nome',
   """Un parametro può avere un **valore predefinito**: se non lo passi, usa quello. Chiamando, puoi anche indicare i parametri **per nome**:

```csharp
public static string Saluta(string nome, string saluto = "Ciao")
    => $"{saluto}, {nome}!";

Saluta("Ada")                    // "Ciao, Ada!"
Saluta("Ada", saluto: "Salve")   // "Salve, Ada!"
```""",
   'static int Potenza(int b, int e = 2) => (int)Math.Pow(b, e);',
   'Nella classe `Bar` scrivi `Barra(int pieni, int totale = 10, char simbolo = \'#\')`: `pieni` simboli seguiti da trattini fino a `totale` (`Barra(3, 5)` → `"###--"`).',
   cls('Bar', "public static string Barra(int pieni, int totale = 10, char simbolo = '#')\n{\n    return new string(simbolo, pieni) + new string('-', totale - pieni);\n}"),
   "eq(\"predefiniti\", Bar.Barra(3), \"###-------\");\neq(\"totale\", Bar.Barra(3, 5), \"###--\");\neq(\"per nome\", Bar.Barra(2, simbolo: '*', totale: 4), \"**--\");",
   ["`new string(simbolo, pieni)` ripete un carattere.", "I predefiniti si scrivono `int totale = 10`."], start=cls('Bar', '// scrivi qui il metodo Barra')),
 L('04-params', 'Quanti argomenti vuoi: params',
   """Con `params` un metodo accetta **quanti argomenti vuoi**; dentro, sono un array:

```csharp
public static int Somma(params int[] numeri)
{
    int t = 0;
    foreach (int n in numeri) t += n;
    return t;
}
Somma(1, 2, 3);   // 6
Somma();          // 0
```""",
   'static void Saluta(params string[] nomi)\n{\n    foreach (var n in nomi) Console.WriteLine("Ciao " + n);\n}',
   'Nella classe `Num` scrivi `Massimo(int primo, params int[] altri)`.',
   cls('Num', 'public static int Massimo(int primo, params int[] altri)\n{\n    int m = primo;\n    foreach (int n in altri)\n    {\n        if (n > m) m = n;\n    }\n    return m;\n}'),
   'eq("tre numeri", Num.Massimo(3, 9, 2), 9);\neq("uno solo", Num.Massimo(-4), -4);',
   ['`altri` è un `int[]`.', 'Parti da `m = primo`.'], start=cls('Num', '// scrivi qui il metodo Massimo')),
 L('05-out', 'Più risultati: out',
   """Un parametro `out` permette a un metodo di **restituire più valori**: il metodo è obbligato ad assegnarlo.

```csharp
public static void Dividi(int a, int b, out int q, out int r)
{
    q = a / b;
    r = a % b;
}
Dividi(17, 5, out int q, out int r);   // q = 3, r = 2
```

Lo usa anche `int.TryParse("42", out int n)`.""",
   'if (int.TryParse("12", out int n)) Console.WriteLine(n * 2);',
   'Nella classe `Stat` scrivi `void MinMax(int[] v, out int min, out int max)`.',
   cls('Stat', 'public static void MinMax(int[] v, out int min, out int max)\n{\n    min = v[0];\n    max = v[0];\n    foreach (int x in v)\n    {\n        if (x < min) min = x;\n        if (x > max) max = x;\n    }\n}'),
   'Stat.MinMax(new[] { 4, -2, 9, 3 }, out int a, out int b);\neq("min", a, -2);\neq("max", b, 9);\nStat.MinMax(new[] { 7 }, out a, out b);\neq("uno solo", a + b, 14);',
   ['Assegna `min` e `max` al primo elemento.', 'Poi aggiornali in un `foreach`.'], start=cls('Stat', '// scrivi qui il metodo MinMax')),
 L('06-ricorsione', 'Ricorsione',
   """Un metodo **ricorsivo** chiama sé stesso su un problema più piccolo, fino a un caso base:

```csharp
public static int Fattoriale(int n)
{
    if (n <= 1) return 1;
    return n * Fattoriale(n - 1);
}
```""",
   'static int Somma(int n) => n == 0 ? 0 : n + Somma(n - 1);',
   'Nella classe `Ric` scrivi `Potenza(int b, int e)` e `Fib(int n)` in modo ricorsivo.',
   cls('Ric', 'public static int Potenza(int b, int e)\n{\n    if (e == 0) return 1;\n    return b * Potenza(b, e - 1);\n}\n\npublic static int Fib(int n)\n{\n    if (n < 2) return n;\n    return Fib(n - 1) + Fib(n - 2);\n}'),
   'eq("2^10", Ric.Potenza(2, 10), 1024);\neq("3^0", Ric.Potenza(3, 0), 1);\neq("fib 10", Ric.Fib(10), 55);\neq("fib 0", Ric.Fib(0), 0);',
   ['`Potenza`: caso base `e == 0`.', '`Fib`: casi base `n < 2`.'], start=stub('Ric', [('int Potenza(int b, int e)', '0'), ('int Fib(int n)', '-1')])),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per metodi.', [
   ("Nella classe `Alchimia` scrivi `Converti(double gradi, char verso = 'F')`: `'F'` da Celsius a Fahrenheit, `'C'` il contrario.", "eq(\"37\", Alchimia.Converti(37), 98.6);\neq(\"212 F\", Alchimia.Converti(212, 'C'), 100.0);", ['Un parametro facoltativo.', 'Il contrario: `(gradi - 32) * 5 / 9`.']),
   ('Aggiungi `Media(params double[] valori)` (0 se nessuno).', 'eq("tre", Alchimia.Media(1, 2, 6), 3.0);\neq("nessuno", Alchimia.Media(), 0.0);', ['`valori.Length == 0`', 'Somma e dividi.']),
   ('Aggiungi `Mcd(int a, int b)` ricorsivo (Euclide).', 'eq("12 e 18", Alchimia.Mcd(12, 18), 6);\neq("17 e 5", Alchimia.Mcd(17, 5), 1);\neq("con 0", Alchimia.Mcd(7, 0), 7);', ['Caso base `b == 0`.', '`return Mcd(b, a % b);`']),
 ], cls('Alchimia', "public static double Converti(double gradi, char verso = 'F')\n{\n    if (verso == 'F') return gradi * 9 / 5 + 32;\n    return (gradi - 32) * 5 / 9;\n}\n\npublic static double Media(params double[] valori)\n{\n    if (valori.Length == 0) return 0;\n    double s = 0;\n    foreach (double v in valori) s += v;\n    return s / valori.Length;\n}\n\npublic static int Mcd(int a, int b)\n{\n    if (b == 0) return a;\n    return Mcd(b, a % b);\n}"),
   cls('Alchimia', '// scrivi qui i metodi public static')))

# ------------------------------------------------------------ 5
sec('Stringhe', 'indici e Substring, confronti, IndexOf, StringBuilder, Split e Join, char e Parse', [
 L('01-substring', 'Lettere e lunghezza',
   """```csharp
string s = "pixel";
s.Length            // 5
s[0]                // 'p' (un char)
s.Substring(1, 3)   // "ixe" (da 1, lunga 3)
s.Substring(3)      // "el"
s[^1]               // 'l' (l'ultimo)
```""",
   'string n = "Leonardo";\nConsole.WriteLine($"{n[0]} {n.Length}");',
   'Nella classe `Testi` completa `Codice(string nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   cls('Testi', 'public static string Codice(string nome)\n{\n    return nome.Substring(0, 3) + nome.Substring(nome.Length - 2);\n}'),
   'eq("Leonardo", Testi.Codice("Leonardo"), "Leodo");\neq("Pixel", Testi.Codice("Pixel"), "Pixel");',
   ['Le prime 3: `nome.Substring(0, 3)`.', 'Le ultime 2: `nome.Substring(nome.Length - 2)`.'], start=stub('Testi', [('string Codice(string nome)', '""')])),
 L('02-confronti', 'Confrontare stringhe',
   """In C# `==` tra stringhe confronta il **testo** (non come in Java!). Per ignorare maiuscole e minuscole si usa `string.Equals` con `StringComparison.OrdinalIgnoreCase`; `Trim()` toglie gli spazi ai lati:

```csharp
"ciao" == "ciao"                                                  // true
string.Equals("Ciao", "CIAO", StringComparison.OrdinalIgnoreCase)  // true
"  re ".Trim()                                                    // "re"
```""",
   'string s = "drago";\nConsole.WriteLine(s == "drago");',
   'Nella classe `Testi` completa `StessaParola(string a, string b)`: vero se sono uguali ignorando maiuscole e spazi ai lati.',
   cls('Testi', 'public static bool StessaParola(string a, string b)\n{\n    return string.Equals(a.Trim(), b.Trim(), StringComparison.OrdinalIgnoreCase);\n}'),
   'eq("maiuscole", Testi.StessaParola("Drago", "DRAGO"), true);\neq("spazi", Testi.StessaParola("  elfo ", "Elfo"), true);\neq("diverse", Testi.StessaParola("orco", "orchi"), false);',
   ['`a.Trim()` toglie gli spazi ai lati.', '`StringComparison.OrdinalIgnoreCase`'], start=stub('Testi', [('bool StessaParola(string a, string b)', 'a == b')])),
 L('03-indexof', 'Cercare: IndexOf e Contains',
   """```csharp
"banana".IndexOf("nan")      // 2
"banana".IndexOf("x")        // -1 (non c'è)
"banana".IndexOf("a", 2)     // 3 (cerca da 2 in poi)
"banana".Contains("ana")     // true
"banana".Replace("a", "o")   // "bonono"
```""",
   'string f = "il drago rosso";\nConsole.WriteLine(f.Contains("drago") + " " + f.IndexOf("rosso"));',
   'Nella classe `Testi` completa `Conta(string testo, string parola)`: quante volte compare `parola` (anche sovrapposta).',
   cls('Testi', 'public static int Conta(string testo, string parola)\n{\n    int n = 0;\n    int pos = testo.IndexOf(parola);\n    while (pos != -1)\n    {\n        n++;\n        pos = testo.IndexOf(parola, pos + 1);\n    }\n    return n;\n}'),
   'eq("an", Testi.Conta("banana", "an"), 2);\neq("sovrapposte", Testi.Conta("aaa", "aa"), 2);\neq("nessuna", Testi.Conta("ciao", "x"), 0);',
   ['Un ciclo finché `IndexOf` non dà -1.', 'Riparti da `pos + 1`.'], start=stub('Testi', [('int Conta(string testo, string parola)', '-1')])),
 L('04-stringbuilder', 'Costruire testo: StringBuilder',
   """Le `string` non si possono modificare: ogni `+` ne crea una nuova. Per costruire un testo pezzo per pezzo si usa `StringBuilder` (in `System.Text`):

```csharp
var sb = new StringBuilder();
for (int i = 0; i < 3; i++) sb.Append("ab");
sb.Append('!');
string s = sb.ToString();
```""",
   'var sb = new StringBuilder("pixel");\nsb.Insert(0, ">> ");\nConsole.WriteLine(sb);',
   'Nella classe `Testi` completa `Quadrato(int n)`: n righe di n `#` separate da `"\\n"` (senza a capo finale), con uno `StringBuilder`.',
   cls('Testi', 'public static string Quadrato(int n)\n{\n    var sb = new StringBuilder();\n    for (int r = 0; r < n; r++)\n    {\n        if (r > 0) sb.Append("\\n");\n        for (int c = 0; c < n; c++) sb.Append(\'#\');\n    }\n    return sb.ToString();\n}'),
   'eq("2", Testi.Quadrato(2), "##\\n##");\neq("3", Testi.Quadrato(3), "###\\n###\\n###");\neq("0", Testi.Quadrato(0), "");',
   ['`sb.Append(\'#\')` in un ciclo annidato.', 'Aggiungi `"\\n"` solo tra le righe.'], start=stub('Testi', [('string Quadrato(int n)', '""')])),
 L('05-split', 'Spezzare e unire: Split e Join',
   """- `s.Split(' ')` spezza in un array di `string`; con `StringSplitOptions.RemoveEmptyEntries` salta i pezzi vuoti (spazi doppi)
- `string.Join("-", parti)` unisce

```csharp
string[] p = "a,b,c".Split(',');
string.Join(" / ", p)   // "a / b / c"
"  a  b ".Split(' ', StringSplitOptions.RemoveEmptyEntries)   // ["a", "b"]
```""",
   'string[] p = "rosso verde blu".Split(\' \');\nConsole.WriteLine(p.Length + " " + string.Join("+", p));',
   'Nella classe `Testi` completa `Slug(string titolo)`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).',
   cls('Testi', 'public static string Slug(string titolo)\n{\n    return string.Join("-", titolo.ToLower().Split(\' \', StringSplitOptions.RemoveEmptyEntries));\n}'),
   'eq("titolo", Testi.Slug("  Il Drago  Rosso "), "il-drago-rosso");\neq("una parola", Testi.Slug("Pixel"), "pixel");',
   ['`ToLower()` e poi `Split` saltando i vuoti.', '`string.Join("-", ...)`'], start=stub('Testi', [('string Slug(string titolo)', '""')])),
 L('06-char', 'Caratteri e numeri',
   """- `char.IsDigit(c)`, `char.IsLetter(c)`, `char.ToUpper(c)`
- `int.Parse("42")` → 42 (errore se non è un numero); `int.TryParse` invece restituisce `false`
- `foreach (char c in s)` scorre le lettere

```csharp
foreach (char c in "R2D2")
    if (char.IsDigit(c)) ...
```""",
   'int n = int.Parse("12");\nConsole.WriteLine(n * 2 + " " + char.IsLetter(\'x\'));',
   'Nella classe `Testi` completa `SommaCifre(string s)`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4). `c - \'0\'` dà il valore di una cifra.',
   cls('Testi', "public static int SommaCifre(string s)\n{\n    int t = 0;\n    foreach (char c in s)\n    {\n        if (char.IsDigit(c)) t += c - '0';\n    }\n    return t;\n}"),
   'eq("R2-D2", Testi.SommaCifre("R2-D2"), 4);\neq("data", Testi.SommaCifre("3/12"), 6);\neq("nessuna", Testi.SommaCifre("ciao"), 0);',
   ['`foreach (char c in s)`', "`t += c - '0';`"], start=stub('Testi', [('int SommaCifre(string s)', '-1')])),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Nella classe `Scriba` scrivi `Acronimo(string frase)`: le iniziali maiuscole.', 'eq("PNG", Scriba.Acronimo("portable network graphics"), "PNG");\neq("spazi", Scriba.Acronimo("  ciao  mondo "), "CM");', ['`Split(\' \', StringSplitOptions.RemoveEmptyEntries)`', 'Uno `StringBuilder` con `char.ToUpper(p[0])`.']),
   ('Aggiungi `Palindroma(string s)` (ignora spazi e maiuscole).', 'eq("Anna", Scriba.Palindroma("Anna"), true);\neq("frase", Scriba.Palindroma("I topi non avevano nipoti"), true);\neq("no", Scriba.Palindroma("pixel"), false);', ['`s.Replace(" ", "").ToLower()`', 'Confronta le lettere dalle due estremità con un ciclo.']),
   ('Aggiungi `Censura(string frase, string parola)`: ogni occorrenza diventa tanti `*`.', 'eq("bug", Scriba.Censura("un bug e un altro bug", "bug"), "un *** e un altro ***");\neq("niente", Scriba.Censura("tutto ok", "bug"), "tutto ok");', ["`new string('*', parola.Length)`", '`frase.Replace(parola, ...)`']),
 ], cls('Scriba', "public static string Acronimo(string frase)\n{\n    var sb = new StringBuilder();\n    foreach (string p in frase.Split(' ', StringSplitOptions.RemoveEmptyEntries))\n    {\n        sb.Append(char.ToUpper(p[0]));\n    }\n    return sb.ToString();\n}\n\npublic static bool Palindroma(string s)\n{\n    string p = s.Replace(\" \", \"\").ToLower();\n    for (int i = 0; i < p.Length / 2; i++)\n    {\n        if (p[i] != p[p.Length - 1 - i]) return false;\n    }\n    return true;\n}\n\npublic static string Censura(string frase, string parola)\n{\n    return frase.Replace(parola, new string('*', parola.Length));\n}"),
   cls('Scriba', '// scrivi qui i metodi public static')))

# ------------------------------------------------------------ 6
sec('Array e liste', 'array, foreach, Array.Sort, List, modificare, Sort e Contains', [
 L('01-array', 'Array',
   """Un **array** ha una lunghezza fissa e gli indici partono da 0:

```csharp
int[] voti = { 7, 9, 6 };
voti[0]         // 7
voti.Length     // 3
voti[^1]        // 6 (l'ultimo)
int[] vuoti = new int[5];   // cinque zeri
```""",
   'int[] n = { 4, 8, 15 };\nConsole.WriteLine(n[1] + n[2]);',
   'Nella classe `Arr` completa `Ultimo(int[] v)`: l\'ultimo elemento, oppure -1 se l\'array è vuoto.',
   cls('Arr', 'public static int Ultimo(int[] v)\n{\n    if (v.Length == 0) return -1;\n    return v[v.Length - 1];\n}'),
   'eq("tre", Arr.Ultimo(new[] { 4, 8, 15 }), 15);\neq("vuoto", Arr.Ultimo(new int[0]), -1);',
   ['`v.Length == 0`', 'L\'ultimo è `v[v.Length - 1]` (o `v[^1]`).'], start=stub('Arr', [('int Ultimo(int[] v)', '0')])),
 L('02-foreach', 'Scorrere: foreach',
   """Il ciclo **foreach** scorre tutti gli elementi senza indici:

```csharp
int somma = 0;
foreach (int v in voti) somma += v;
```""",
   'string[] zaino = { "spada", "mappa" };\nforeach (string o in zaino) Console.WriteLine(o);',
   'Nella classe `Arr` completa `Media(int[] v)` (0 se vuoto).',
   cls('Arr', 'public static double Media(int[] v)\n{\n    if (v.Length == 0) return 0;\n    int s = 0;\n    foreach (int x in v) s += x;\n    return (double)s / v.Length;\n}'),
   'eq("4 voti", Arr.Media(new[] { 6, 7, 8, 10 }), 7.75);\neq("vuoto", Arr.Media(new int[0]), 0.0);',
   ['`foreach (int x in v) s += x;`', 'Il cast `(double)` per la virgola.'], start=stub('Arr', [('double Media(int[] v)', '-1')])),
 L('03-array-sort', 'Ordinare un array',
   """```csharp
int[] v = { 5, 2, 9 };
Array.Sort(v);                 // { 2, 5, 9 }
Array.Reverse(v);              // { 9, 5, 2 }
int[] c = (int[])v.Clone();    // una copia
```""",
   'int[] v = { 3, 1, 2 };\nArray.Sort(v);\nConsole.WriteLine(string.Join(", ", v));',
   'Nella classe `Arr` completa `Podio(int[] punteggi)`: un **nuovo** array con i 3 punteggi più alti dal più alto (senza modificare l\'originale).',
   cls('Arr', 'public static int[] Podio(int[] punteggi)\n{\n    int[] c = (int[])punteggi.Clone();\n    Array.Sort(c);\n    int n = c.Length;\n    return new[] { c[n - 1], c[n - 2], c[n - 3] };\n}'),
   'int[] p = { 40, 90, 10, 70, 85 };\neq("podio", Arr.Podio(p), new[] { 90, 85, 70 });\neq("originale", p, new[] { 40, 90, 10, 70, 85 });',
   ['Copia con `(int[])punteggi.Clone()` e ordina la copia.', 'I più alti sono in fondo.'], start=stub('Arr', [('int[] Podio(int[] punteggi)', 'punteggi')])),
 L('04-list', 'Liste che crescono: List',
   """Una `List<T>` cresce e si accorcia:

```csharp
var zaino = new List<string>();
zaino.Add("spada");
zaino.Add("mappa");
zaino[0]                   // "spada"
zaino.Count                // 2 (nelle liste si chiama Count!)
zaino.Remove("mappa");
zaino.Contains("spada")    // true
```""",
   'var n = new List<int> { 1, 2 };\nn.Add(3);\nConsole.WriteLine(string.Join(" ", n));',
   'Nella classe `Liste` completa `Pari(List<int> numeri)`: una nuova lista con i soli pari.',
   cls('Liste', 'public static List<int> Pari(List<int> numeri)\n{\n    var r = new List<int>();\n    foreach (int n in numeri)\n    {\n        if (n % 2 == 0) r.Add(n);\n    }\n    return r;\n}'),
   'eq("pari", Liste.Pari(new List<int> { 1, 2, 3, 4, 6 }), new[] { 2, 4, 6 });\neq("nessuno", Liste.Pari(new List<int> { 1, 3 }), new int[0]);',
   ['`var r = new List<int>();`', '`r.Add(n)` se è pari.'], start=stub('Liste', [('List<int> Pari(List<int> numeri)', 'null')])),
 L('05-modificare', 'Modificare una lista',
   """```csharp
lista.Insert(0, x);     // inserisce in testa
lista.RemoveAt(0);      // toglie il primo (per posizione)
lista[1] = y;           // sostituisce
lista.IndexOf(x)        // posizione o -1
```""",
   'var c = new List<string> { "Ada", "Bob" };\nc.Insert(0, "Zoe");\nConsole.WriteLine(string.Join(", ", c));',
   'Nella classe `Liste` completa `Turno(List<string> coda, string nuovo)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.',
   cls('Liste', 'public static string Turno(List<string> coda, string nuovo)\n{\n    coda.Add(nuovo);\n    string primo = coda[0];\n    coda.RemoveAt(0);\n    return primo;\n}'),
   'var c = new List<string> { "Ada", "Bob" };\neq("esce il primo", Liste.Turno(c, "Cid"), "Ada");\neq("coda", c, new[] { "Bob", "Cid" });',
   ['`coda.Add(nuovo);`', 'Salva `coda[0]` prima di `RemoveAt(0)`.'], start=stub('Liste', [('string Turno(List<string> coda, string nuovo)', '""')])),
 L('06-sort', 'Ordinare liste',
   """```csharp
lista.Sort();                        // crescente
lista.Sort((a, b) => b.CompareTo(a)); // decrescente
lista.Reverse();
var copia = new List<int>(lista);    // una copia
```""",
   'var v = new List<int> { 5, 20, 3 };\nv.Sort();\nConsole.WriteLine(string.Join(" ", v));',
   'Nella classe `Liste` completa `OrdinateUniche(List<string> parole)`: una nuova lista senza doppioni, in ordine alfabetico (usa `string.CompareOrdinal` nel `Sort`).',
   cls('Liste', 'public static List<string> OrdinateUniche(List<string> parole)\n{\n    var r = new List<string>();\n    foreach (string p in parole)\n    {\n        if (!r.Contains(p)) r.Add(p);\n    }\n    r.Sort(string.CompareOrdinal);\n    return r;\n}'),
   'eq("uniche", Liste.OrdinateUniche(new List<string> { "mappa", "corda", "mappa", "arco" }), new[] { "arco", "corda", "mappa" });',
   ['Aggiungi solo se `!r.Contains(p)`.', 'Poi `r.Sort(string.CompareOrdinal)`.'], start=stub('Liste', [('List<string> OrdinateUniche(List<string> parole)', 'parole')])),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Nella classe `Stiva` scrivi `Conta(int[] v, int x)`.', 'eq("tre 1", Stiva.Conta(new[] { 1, 3, 1, 1 }, 1), 3);\neq("nessuno", Stiva.Conta(new[] { 2 }, 9), 0);', ['Un foreach e un contatore.', 'Confronta `n == x`.']),
   ('Aggiungi `AggiungiUnico(List<string> lista, string oggetto)`: aggiunge solo se manca e restituisce la lista.', 'eq("aggiunto", Stiva.AggiungiUnico(new List<string> { "a" }, "b"), new[] { "a", "b" });\neq("doppione", Stiva.AggiungiUnico(new List<string> { "a" }, "a"), new[] { "a" });', ['`if (!lista.Contains(oggetto))`', 'Poi `return lista;`']),
   ('Aggiungi `UnisciOrdinate(List<int> a, List<int> b)`: una nuova lista con tutti gli elementi, ordinata.', 'eq("unite", Stiva.UnisciOrdinate(new List<int> { 5, 1 }, new List<int> { 3, 9 }), new[] { 1, 3, 5, 9 });', ['`new List<int>(a)` copia a.', '`AddRange(b)` e poi `Sort()`.']),
 ], cls('Stiva', 'public static int Conta(int[] v, int x)\n{\n    int c = 0;\n    foreach (int n in v) if (n == x) c++;\n    return c;\n}\n\npublic static List<string> AggiungiUnico(List<string> lista, string oggetto)\n{\n    if (!lista.Contains(oggetto)) lista.Add(oggetto);\n    return lista;\n}\n\npublic static List<int> UnisciOrdinate(List<int> a, List<int> b)\n{\n    var r = new List<int>(a);\n    r.AddRange(b);\n    r.Sort();\n    return r;\n}'),
   cls('Stiva', '// scrivi qui i metodi public static')))

# ------------------------------------------------------------ 7
sec('Dizionari e insiemi', 'Dictionary, TryGetValue, contare, scorrere, HashSet', [
 L('01-dictionary', 'Dizionari: Dictionary',
   """Un `Dictionary` associa chiavi e valori:

```csharp
var prezzi = new Dictionary<string, int>();
prezzi["spada"] = 50;           // aggiunge o sostituisce
prezzi["spada"]                 // 50
prezzi.ContainsKey("arco")      // false
prezzi.Count
```

Attenzione: leggere `prezzi["arco"]` se la chiave non c'è causa un **errore**.""",
   'var capitali = new Dictionary<string, string> { ["Italia"] = "Roma" };\nConsole.WriteLine(capitali["Italia"]);',
   'Nella classe `Mappe` completa `Drago()`: crea un dizionario con `"vita"` → 100 e `"forza"` → 12, togli 30 alla vita, aggiungi `"livello"` → 5 e restituiscilo.',
   cls('Mappe', 'public static Dictionary<string, int> Drago()\n{\n    var d = new Dictionary<string, int>();\n    d["vita"] = 100;\n    d["forza"] = 12;\n    d["vita"] -= 30;\n    d["livello"] = 5;\n    return d;\n}'),
   'var d = Mappe.Drago();\neq("vita", d["vita"], 70);\neq("forza", d["forza"], 12);\neq("livello", d["livello"], 5);\neq("quante chiavi", d.Count, 3);',
   ['`d["vita"] = 100;`', '`d["vita"] -= 30;`'], start=stub('Mappe', [('Dictionary<string, int> Drago()', 'null')])),
 L('02-trygetvalue', 'Chiavi che mancano',
   """Per leggere senza rischiare errori:

```csharp
if (prezzi.TryGetValue("arco", out int p)) { ... }   // false se manca
prezzi.GetValueOrDefault("arco", 0)                  // 0 se manca
```""",
   'var p = new Dictionary<string, int> { ["mela"] = 1 };\nConsole.WriteLine(p.GetValueOrDefault("pera", -1));',
   'Nella classe `Mappe` completa `Prezzo(Dictionary<string, int> listino, string oggetto)`: il prezzo oppure -1.',
   cls('Mappe', 'public static int Prezzo(Dictionary<string, int> listino, string oggetto)\n{\n    return listino.TryGetValue(oggetto, out int p) ? p : -1;\n}'),
   'var l = new Dictionary<string, int> { ["spada"] = 50, ["sasso"] = 0 };\neq("presente", Mappe.Prezzo(l, "spada"), 50);\neq("gratis", Mappe.Prezzo(l, "sasso"), 0);\neq("assente", Mappe.Prezzo(l, "arco"), -1);',
   ['`listino.TryGetValue(oggetto, out int p)`', 'Oppure `GetValueOrDefault(oggetto, -1)`.'], start=stub('Mappe', [('int Prezzo(Dictionary<string, int> listino, string oggetto)', 'listino[oggetto]')])),
 L('03-contare', 'Contare con un dizionario',
   """Per contare: se la chiave c'è aumenti, altrimenti parti da 1. In una riga:

```csharp
var c = new Dictionary<string, int>();
foreach (string p in parole)
    c[p] = c.GetValueOrDefault(p) + 1;
```""",
   'var c = new Dictionary<char, int>();\nforeach (char l in "mamma") c[l] = c.GetValueOrDefault(l) + 1;\nConsole.WriteLine(c[\'m\']);',
   'Nella classe `Mappe` completa `ContaParole(string frase)`: parola (minuscola) → quante volte compare.',
   cls('Mappe', "public static Dictionary<string, int> ContaParole(string frase)\n{\n    var c = new Dictionary<string, int>();\n    foreach (string p in frase.ToLower().Split(' ', StringSplitOptions.RemoveEmptyEntries))\n    {\n        c[p] = c.GetValueOrDefault(p) + 1;\n    }\n    return c;\n}"),
   'var c = Mappe.ContaParole("Il gatto e il topo");\neq("il", c["il"], 2);\neq("gatto", c["gatto"], 1);\neq("parole diverse", c.Count, 4);',
   ['Spezza con `Split`.', '`c[p] = c.GetValueOrDefault(p) + 1;`'], start=stub('Mappe', [('Dictionary<string, int> ContaParole(string frase)', 'null')])),
 L('04-scorrere', 'Scorrere un dizionario',
   """Un `Dictionary` non ha un ordine garantito. Un `SortedDictionary` tiene le chiavi **ordinate**. Si scorre con `foreach` sulle coppie:

```csharp
var voti = new SortedDictionary<string, int> { ["Zoe"] = 7, ["Ada"] = 9 };
foreach (var (nome, voto) in voti)
    Console.WriteLine($"{nome}: {voto}");   // Ada prima di Zoe
```""",
   'var m = new SortedDictionary<string, int> { ["b"] = 2, ["a"] = 1 };\nforeach (var kv in m) Console.WriteLine(kv.Key + "=" + kv.Value);',
   'Nella classe `Mappe` completa `Promossi(Dictionary<string, int> voti)`: la lista dei nomi con voto almeno 6, in ordine alfabetico.',
   cls('Mappe', 'public static List<string> Promossi(Dictionary<string, int> voti)\n{\n    var r = new List<string>();\n    foreach (var (nome, voto) in new SortedDictionary<string, int>(voti, StringComparer.Ordinal))\n    {\n        if (voto >= 6) r.Add(nome);\n    }\n    return r;\n}'),
   'eq("promossi", Mappe.Promossi(new Dictionary<string, int> { ["Zoe"] = 7, ["Bob"] = 5, ["Ada"] = 6, ["Cid"] = 10 }), new[] { "Ada", "Cid", "Zoe" });',
   ['`new SortedDictionary<string, int>(voti)` ordina le chiavi.', '`foreach (var (nome, voto) in ...)`'], start=stub('Mappe', [('List<string> Promossi(Dictionary<string, int> voti)', 'null')])),
 L('05-hashset', 'Insiemi: HashSet',
   """Un `HashSet` non ha doppioni:

```csharp
var visti = new HashSet<string>();
visti.Add("a");      // true
visti.Add("a");      // false: c'era già
visti.Contains("a")  // true
```""",
   'var l = new HashSet<char>("mamma");\nConsole.WriteLine(l.Count);',
   'Nella classe `Mappe` completa `PrimoRipetuto(List<string> v)`: il primo elemento che compare per la seconda volta, oppure `null`.',
   cls('Mappe', 'public static string PrimoRipetuto(List<string> v)\n{\n    var visti = new HashSet<string>();\n    foreach (string x in v)\n    {\n        if (!visti.Add(x)) return x;\n    }\n    return null;\n}'),
   'eq("ripetuto", Mappe.PrimoRipetuto(new List<string> { "a", "b", "c", "b", "a" }), "b");\neq("nessuno", Mappe.PrimoRipetuto(new List<string> { "x", "y" }), null);',
   ['`visti.Add(x)` restituisce `false` se c\'era già!', 'Altrimenti `return null;`'], start=stub('Mappe', [('string PrimoRipetuto(List<string> v)', '""')])),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in dizionari.', [
   ('Nella classe `Biblioteca` scrivi `PerIniziale(List<string> nomi)` → `Dictionary<char, List<string>>` (nell\'ordine originale).', "var g = Biblioteca.PerIniziale(new List<string> { \"Ada\", \"Bob\", \"Alan\" });\neq(\"A\", g['A'], new[] { \"Ada\", \"Alan\" });\neq(\"B\", g['B'], new[] { \"Bob\" });", ['Se la chiave manca, crea una lista nuova.', '`g[n[0]].Add(n)`']),
   ('Aggiungi `PiuFrequente(List<string> v)` (a parità, il primo in ordine alfabetico).', 'eq("frequente", Biblioteca.PiuFrequente(new List<string> { "b", "a", "b", "a", "c" }), "a");', ['Conta in un `SortedDictionary` (già ordinato).', 'Aggiorna solo se il conteggio è strettamente maggiore.']),
   ('Aggiungi `Mancanti(List<string> richiesti, List<string> posseduti)`: i richiesti non posseduti, ordinati e senza doppioni.', 'eq("mancanti", Biblioteca.Mancanti(new List<string> { "mappa", "corda", "torcia", "mappa" }, new List<string> { "corda" }), new[] { "mappa", "torcia" });', ['Un `SortedSet<string>` con i richiesti.', '`ExceptWith(posseduti)` e poi `new List<string>(set)`.']),
 ], cls('Biblioteca', 'public static Dictionary<char, List<string>> PerIniziale(List<string> nomi)\n{\n    var g = new Dictionary<char, List<string>>();\n    foreach (string n in nomi)\n    {\n        if (!g.ContainsKey(n[0])) g[n[0]] = new List<string>();\n        g[n[0]].Add(n);\n    }\n    return g;\n}\n\npublic static string PiuFrequente(List<string> v)\n{\n    var c = new SortedDictionary<string, int>(StringComparer.Ordinal);\n    foreach (string x in v) c[x] = c.GetValueOrDefault(x) + 1;\n    string best = null;\n    int n = 0;\n    foreach (var (k, val) in c)\n    {\n        if (val > n)\n        {\n            best = k;\n            n = val;\n        }\n    }\n    return best;\n}\n\npublic static List<string> Mancanti(List<string> richiesti, List<string> posseduti)\n{\n    var s = new SortedSet<string>(richiesti, StringComparer.Ordinal);\n    s.ExceptWith(posseduti);\n    return new List<string>(s);\n}'),
   cls('Biblioteca', '// scrivi qui i metodi public static')))

# ------------------------------------------------------------ 8
sec('Classi e oggetti', 'campi e costruttori, metodi, proprietà, ToString, membri static, record', [
 L('01-classe', 'Classi e oggetti',
   """Una **classe** è uno stampo; con `new` si creano gli **oggetti**. Il **costruttore** ha il nome della classe; `this` indica l'oggetto stesso. In C# i membri sono privati se non scrivi `public`.

```csharp
class Eroe
{
    public string Nome;
    public int Vita;

    public Eroe(string nome)
    {
        Nome = nome;
        Vita = 100;
    }
}
var ada = new Eroe("Ada");
ada.Vita -= 10;
```""",
   'class Punto\n{\n    public int X, Y;\n    public Punto(int x, int y) { X = x; Y = y; }\n}',
   'Crea la classe `Pozione` con i campi pubblici `Nome`, `Potenza` e `Usata` (bool) e il costruttore `Pozione(string nome, int potenza)` (`Usata` parte da `false`).',
   'class Pozione\n{\n    public string Nome;\n    public int Potenza;\n    public bool Usata;\n\n    public Pozione(string nome, int potenza)\n    {\n        Nome = nome;\n        Potenza = potenza;\n        Usata = false;\n    }\n}\n',
   'var p = new Pozione("cura", 20);\neq("nome", p.Nome, "cura");\neq("potenza", p.Potenza, 20);\neq("non usata", p.Usata, false);',
   ['Il costruttore è `public` e non ha tipo di ritorno.', '`Nome = nome;`'], start='class Pozione\n{\n    // scrivi qui\n}\n'),
 L('02-metodi', 'Metodi degli oggetti',
   """I metodi **senza** `static` lavorano sull'oggetto e ne usano i campi:

```csharp
class Rettangolo
{
    public int Base, Altezza;
    public Rettangolo(int b, int h) { Base = b; Altezza = h; }
    public int Area() => Base * Altezza;
}
new Rettangolo(3, 4).Area()   // 12
```""",
   'class Contatore\n{\n    public int N;\n    public void Incrementa() => N++;\n}',
   'Crea la classe `Rettangolo` (costruttore con base e altezza) con i metodi `Area()`, `Perimetro()` e `Quadrato()`.',
   'class Rettangolo\n{\n    public int Base, Altezza;\n\n    public Rettangolo(int b, int h)\n    {\n        Base = b;\n        Altezza = h;\n    }\n\n    public int Area() => Base * Altezza;\n\n    public int Perimetro() => 2 * (Base + Altezza);\n\n    public bool Quadrato() => Base == Altezza;\n}\n',
   'var r = new Rettangolo(3, 4);\neq("area", r.Area(), 12);\neq("perimetro", r.Perimetro(), 14);\neq("non quadrato", r.Quadrato(), false);\neq("quadrato", new Rettangolo(2, 2).Quadrato(), true);',
   ['Niente `static` nei metodi, ma `public` sì.', 'Usano direttamente `Base` e `Altezza`.'], start='class Rettangolo\n{\n    // scrivi qui\n}\n'),
 L('03-proprieta', 'Proprietà',
   """Le **proprietà** sono il modo C# di esporre i dati: da fuori sembrano campi, ma puoi decidere chi può leggerli e scriverli.

```csharp
class Conto
{
    public int Saldo { get; private set; }   // tutti leggono, solo la classe scrive
    public bool Preleva(int x)
    {
        if (x > Saldo) return false;
        Saldo -= x;
        return true;
    }
}
```""",
   'class Moneta\n{\n    public int Valore { get; }\n    public Moneta(int v) { Valore = v; }\n}',
   'Crea la classe `Eroe` con la proprietà `Nome { get; }`, la proprietà `Vita { get; private set; }` (parte da 100), il costruttore `Eroe(string nome)` e i metodi `Colpito(int danno)` (minimo 0) e `Cura(int n)` (massimo 100).',
   'class Eroe\n{\n    public string Nome { get; }\n    public int Vita { get; private set; } = 100;\n\n    public Eroe(string nome)\n    {\n        Nome = nome;\n    }\n\n    public void Colpito(int danno)\n    {\n        Vita = Math.Max(Vita - danno, 0);\n    }\n\n    public void Cura(int n)\n    {\n        Vita = Math.Min(Vita + n, 100);\n    }\n}\n',
   'var e = new Eroe("Ada");\neq("nome", e.Nome, "Ada");\ne.Colpito(30);\neq("colpo", e.Vita, 70);\ne.Cura(50);\neq("massimo 100", e.Vita, 100);\ne.Colpito(500);\neq("minimo 0", e.Vita, 0);',
   ['`Math.Max` e `Math.Min` tengono i limiti.', '`public int Vita { get; private set; } = 100;`'], start='class Eroe\n{\n    // scrivi qui\n}\n'),
 L('04-tostring', 'Descrivere un oggetto: ToString',
   """`ToString()` dice come trasformare l'oggetto in testo: lo usano `Console.WriteLine` e l'interpolazione. Si scrive con `override` perché **ridefinisce** un metodo che tutti gli oggetti hanno.

```csharp
public override string ToString() => $"{Nome} ({Vita} PV)";
```""",
   'class Oro\n{\n    public int N;\n    public override string ToString() => N + " oro";\n}',
   'Crea la classe `Mostro` con `Nome` e `Livello` (costruttore con entrambi) e `ToString()` che restituisce ad esempio `Slime (lv 3)`.',
   'class Mostro\n{\n    public string Nome;\n    public int Livello;\n\n    public Mostro(string nome, int livello)\n    {\n        Nome = nome;\n        Livello = livello;\n    }\n\n    public override string ToString() => $"{Nome} (lv {Livello})";\n}\n',
   'eq("ToString", new Mostro("Slime", 3).ToString(), "Slime (lv 3)");\neq("interpolazione", $"{new Mostro("Topo", 1)}", "Topo (lv 1)");',
   ['`public override string ToString()`', 'Deve essere `public override`.'], start='class Mostro\n{\n    // scrivi qui\n}\n'),
 L('05-static', 'Membri static',
   """Un campo `static` appartiene alla **classe**, non al singolo oggetto: è condiviso da tutti. Utile per contatori e numeri progressivi:

```csharp
class Mostro
{
    public static int Creati = 0;
    public Mostro() { Creati++; }
}
```""",
   'class Punti\n{\n    public static int Totale = 0;\n    public static void Aggiungi(int n) => Totale += n;\n}',
   'Crea la classe `Biglietto` con il campo `static int prossimo = 100` (privato), la proprietà `Numero { get; }` e un costruttore senza parametri che assegna a ogni biglietto il numero successivo (100, 101, 102…).',
   'class Biglietto\n{\n    static int prossimo = 100;\n\n    public int Numero { get; }\n\n    public Biglietto()\n    {\n        Numero = prossimo++;\n    }\n}\n',
   'var a = new Biglietto();\nvar b = new Biglietto();\nvar c = new Biglietto();\neq("primo", a.Numero, 100);\neq("terzo", c.Numero, 102);',
   ['`static int prossimo = 100;`', 'Nel costruttore: `Numero = prossimo++;`'], start='class Biglietto\n{\n    // scrivi qui\n}\n'),
 L('06-record', 'Classi di soli dati: record',
   """Un **record** crea in una riga un tipo immutabile con costruttore, proprietà, uguaglianza per valore e `ToString`:

```csharp
record Punto(int X, int Y)
{
    public int Somma() => X + Y;   // si possono aggiungere metodi
}
var p = new Punto(3, 4);
p.X                          // 3
p == new Punto(3, 4)         // true: confronta i valori
var q = p with { X = 9 };    // una copia con X cambiato
```""",
   'record Gemma(string Colore, int Valore);\nConsole.WriteLine(new Gemma("rubino", 50));',
   'Crea il record `Oggetto(string Nome, int Prezzo, int Quantita)` con il metodo `Totale()`.',
   'record Oggetto(string Nome, int Prezzo, int Quantita)\n{\n    public int Totale() => Prezzo * Quantita;\n}\n',
   'var o = new Oggetto("pozione", 5, 3);\neq("totale", o.Totale(), 15);\neq("proprietà", o.Nome, "pozione");\ncheck("uguaglianza", o == new Oggetto("pozione", 5, 3), "due record con gli stessi valori sono uguali");\neq("with", (o with { Quantita = 10 }).Totale(), 50);',
   ['`record Oggetto(string Nome, int Prezzo, int Quantita) { ... }`', 'Il metodo deve essere `public`.'], start='// scrivi qui il record Oggetto\n'),
], B('Boss: l\'arena degli oggetti', 'Nell\'arena combattono oggetti.', [
   ('Crea la classe `Combattente` con le proprietà `Nome { get; }`, `Vita { get; private set; }`, `Forza { get; }`, il costruttore con i tre valori e i metodi `Vivo()` e `Subisci(int d)` (vita minima 0).', 'var c = new Combattente("A", 30, 10);\nc.Subisci(12);\neq("vita", c.Vita, 18);\nc.Subisci(100);\neq("minimo 0", c.Vita, 0);\neq("sconfitto", c.Vivo(), false);', ['Tutto `public`, metodi senza `static`.', '`Vita = Math.Max(Vita - d, 0);`']),
   ('Aggiungi `Colpisci(Combattente altro)` e `ToString()` → `"A: 30 PV"`.', 'var a = new Combattente("A", 30, 10);\nvar b = new Combattente("B", 15, 4);\na.Colpisci(b);\neq("colpo", b.Vita, 5);\neq("ToString", a.ToString(), "A: 30 PV");', ['`altro.Subisci(Forza);`', 'Ricorda `public override`.']),
   ('Crea la classe `Arena` con `public static string Duello(Combattente a, Combattente b)`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", Arena.Duello(new Combattente("Ada", 20, 8), new Combattente("Bob", 30, 5)), "Ada");', ['`while (a.Vivo() && b.Vivo())`', 'b risponde solo se è vivo.']),
 ], 'class Combattente\n{\n    public string Nome { get; }\n    public int Vita { get; private set; }\n    public int Forza { get; }\n\n    public Combattente(string nome, int vita, int forza)\n    {\n        Nome = nome;\n        Vita = vita;\n        Forza = forza;\n    }\n\n    public bool Vivo() => Vita > 0;\n\n    public void Subisci(int d)\n    {\n        Vita = Math.Max(Vita - d, 0);\n    }\n\n    public void Colpisci(Combattente altro)\n    {\n        altro.Subisci(Forza);\n    }\n\n    public override string ToString() => $"{Nome}: {Vita} PV";\n}\n\nclass Arena\n{\n    public static string Duello(Combattente a, Combattente b)\n    {\n        while (a.Vivo() && b.Vivo())\n        {\n            a.Colpisci(b);\n            if (b.Vivo()) b.Colpisci(a);\n        }\n        return a.Vivo() ? a.Nome : b.Nome;\n    }\n}\n',
   'class Combattente\n{\n    // scrivi qui\n}\n'))

# ------------------------------------------------------------ 9
sec('Ereditarietà ed eccezioni', 'ereditarietà e base, virtual e override, abstract, interface, try/catch, eccezioni tue', [
 L('01-ereditarieta', 'Ereditarietà',
   """Con `: Madre` una classe eredita campi e metodi; `: base(...)` chiama il costruttore della madre:

```csharp
class Personaggio
{
    public string Nome;
    public Personaggio(string nome) { Nome = nome; }
    public string Saluta() => "Ciao, sono " + Nome;
}

class Mago : Personaggio
{
    public int Mana = 50;
    public Mago(string nome) : base(nome) { }
}
```""",
   'class Animale { public int Zampe = 4; }\nclass Gatto : Animale { public bool Fusa = true; }',
   'Data la classe `Personaggio`, crea `Mago` con il campo `Mana` (parte da 50) e il metodo `bool Incanta(int costo)`.',
   'class Personaggio\n{\n    public string Nome;\n\n    public Personaggio(string nome)\n    {\n        Nome = nome;\n    }\n\n    public string Saluta() => "Ciao, sono " + Nome;\n}\n\nclass Mago : Personaggio\n{\n    public int Mana = 50;\n\n    public Mago(string nome) : base(nome) { }\n\n    public bool Incanta(int costo)\n    {\n        if (costo > Mana) return false;\n        Mana -= costo;\n        return true;\n    }\n}\n',
   'var m = new Mago("Merlo");\neq("Saluta ereditato", m.Saluta(), "Ciao, sono Merlo");\neq("incanta", m.Incanta(20), true);\neq("mana", m.Mana, 30);\neq("non basta", m.Incanta(40), false);\ncheck("è un Personaggio", m is Personaggio);',
   ['`class Mago : Personaggio`', 'Il costruttore: `public Mago(string nome) : base(nome) { }`'],
   start='class Personaggio\n{\n    public string Nome;\n\n    public Personaggio(string nome)\n    {\n        Nome = nome;\n    }\n\n    public string Saluta() => "Ciao, sono " + Nome;\n}\n\n// scrivi qui la classe Mago\n'),
 L('02-override', 'Ridefinire: virtual e override',
   """In C# un metodo si può ridefinire solo se la madre lo dichiara `virtual`; la figlia usa `override`. Una variabile del tipo della madre può contenere una figlia, e viene chiamata la versione giusta (**polimorfismo**):

```csharp
class Animale { public virtual string Verso() => "..."; }
class Gatto : Animale { public override string Verso() => "miao"; }
Animale a = new Gatto();
a.Verso();   // "miao"
```""",
   'class A { public virtual int F() => 1; }\nclass B : A { public override int F() => 2; }',
   'Data la classe `Nemico`, crea `Drago` (danno 10, nome `"drago"`) e `Slime` (danno 1, nome `"slime"`), e la classe `Ondata` con `public static int DannoTotale(List<Nemico> v)`.',
   'class Nemico\n{\n    public virtual int Danno() => 1;\n    public virtual string Nome() => "nemico";\n}\n\nclass Drago : Nemico\n{\n    public override int Danno() => 10;\n    public override string Nome() => "drago";\n}\n\nclass Slime : Nemico\n{\n    public override string Nome() => "slime";\n}\n\nclass Ondata\n{\n    public static int DannoTotale(List<Nemico> v)\n    {\n        int t = 0;\n        foreach (Nemico n in v) t += n.Danno();\n        return t;\n    }\n}\n',
   'Nemico d = new Drago();\neq("drago", d.Danno(), 10);\neq("slime nome", new Slime().Nome(), "slime");\neq("slime danno", new Slime().Danno(), 1);\neq("totale", Ondata.DannoTotale(new List<Nemico> { new Drago(), new Slime(), new Drago() }), 21);',
   ['`class Drago : Nemico` con `public override int Danno()`.', 'Nel totale chiami `n.Danno()` senza sapere che nemico è.'],
   start='class Nemico\n{\n    public virtual int Danno() => 1;\n    public virtual string Nome() => "nemico";\n}\n\n// scrivi qui Drago, Slime e Ondata\n'),
 L('03-abstract', 'Classi astratte',
   """Una classe `abstract` non si può creare con `new`; i suoi metodi `abstract` non hanno corpo e le figlie **devono** scriverli con `override`:

```csharp
abstract class Forma
{
    public abstract double Area();
}
class Quadrato : Forma
{
    double lato;
    public Quadrato(double l) { lato = l; }
    public override double Area() => lato * lato;
}
```""",
   'abstract class Suono\n{\n    public abstract string Emetti();\n}',
   'Data la classe astratta `Forma`, crea `Cerchio` (raggio, area `3.14 * r * r`) e `Rett` (base, altezza) e la classe `Forme` con `public static double AreaTotale(List<Forma> forme)`.',
   'abstract class Forma\n{\n    public abstract double Area();\n}\n\nclass Cerchio : Forma\n{\n    double r;\n\n    public Cerchio(double r)\n    {\n        this.r = r;\n    }\n\n    public override double Area() => 3.14 * r * r;\n}\n\nclass Rett : Forma\n{\n    double b, h;\n\n    public Rett(double b, double h)\n    {\n        this.b = b;\n        this.h = h;\n    }\n\n    public override double Area() => b * h;\n}\n\nclass Forme\n{\n    public static double AreaTotale(List<Forma> forme)\n    {\n        double t = 0;\n        foreach (Forma f in forme) t += f.Area();\n        return t;\n    }\n}\n',
   'eq("cerchio", new Cerchio(10).Area(), 314.0);\neq("totale", Forme.AreaTotale(new List<Forma> { new Cerchio(10), new Rett(2, 3) }), 320.0);\neq("vuoto", Forme.AreaTotale(new List<Forma>()), 0.0);',
   ['Ogni figlia ha `public override double Area()`.', 'Nel totale: `f.Area()`.'],
   start='abstract class Forma\n{\n    public abstract double Area();\n}\n\n// scrivi qui Cerchio, Rett e Forme\n'),
 L('04-interface', 'Interfacce',
   """Un'**interfaccia** elenca dei membri che una classe promette di avere. Per convenzione il nome inizia con `I`. Una classe può implementarne **più** di una.

```csharp
interface IVolante
{
    string Vola();
}
class Drago : IVolante
{
    public string Vola() => "il drago vola";
}
```""",
   'interface ISaluto { string Ciao(); }\nclass Gatto : ISaluto { public string Ciao() => "miao"; }',
   'Crea l\'interfaccia `IIncantesimo` con `int Costo()` e `string Nome()`, le classi `Fuoco` (costo 5, nome `"fuoco"`) e `Gelo` (costo 3, `"gelo"`), e la classe `Grimorio` con `public static int CostoTotale(List<IIncantesimo> v)`.',
   'interface IIncantesimo\n{\n    int Costo();\n    string Nome();\n}\n\nclass Fuoco : IIncantesimo\n{\n    public int Costo() => 5;\n    public string Nome() => "fuoco";\n}\n\nclass Gelo : IIncantesimo\n{\n    public int Costo() => 3;\n    public string Nome() => "gelo";\n}\n\nclass Grimorio\n{\n    public static int CostoTotale(List<IIncantesimo> v)\n    {\n        int t = 0;\n        foreach (IIncantesimo i in v) t += i.Costo();\n        return t;\n    }\n}\n',
   'IIncantesimo i = new Fuoco();\neq("fuoco", i.Costo(), 5);\neq("gelo nome", new Gelo().Nome(), "gelo");\neq("totale", Grimorio.CostoTotale(new List<IIncantesimo> { new Fuoco(), new Gelo(), new Gelo() }), 11);',
   ['`class Fuoco : IIncantesimo`', 'I metodi implementati sono `public`.'], start='// scrivi qui l\'interfaccia, le classi e Grimorio\n'),
 L('05-try-catch', 'Gestire gli errori: try e catch',
   """Quando qualcosa va storto C# **lancia un'eccezione**. Con `try`/`catch` la si cattura invece di far fermare il programma:

```csharp
try
{
    int n = int.Parse("ciao");
}
catch (FormatException)
{
    Console.WriteLine("non è un numero");
}
```

`finally` (facoltativo) viene eseguito sempre.""",
   'try\n{\n    int[] v = new int[2];\n    v[5] = 1;\n}\ncatch (IndexOutOfRangeException)\n{\n    Console.WriteLine("fuori dall\'array");\n}',
   'Nella classe `Sicuro` completa `Dividi(int a, int b)`: il risultato di `a / b`, oppure 0 se `b` è zero, **catturando** la `DivideByZeroException` (senza controllare `b` con un `if`).',
   cls('Sicuro', 'public static int Dividi(int a, int b)\n{\n    try\n    {\n        return a / b;\n    }\n    catch (DivideByZeroException)\n    {\n        return 0;\n    }\n}'),
   'eq("normale", Sicuro.Dividi(17, 5), 3);\neq("per zero", Sicuro.Dividi(4, 0), 0);',
   ['Metti `return a / b;` nel `try`.', 'Nel `catch (DivideByZeroException)`, `return 0;`'], start=stub('Sicuro', [('int Dividi(int a, int b)', 'a / b')])),
 L('06-throw', 'Lanciare le tue eccezioni',
   """Con `throw` si lancia un'eccezione. Le tue eccezioni sono classi che estendono `Exception`:

```csharp
class ManaFinito : Exception
{
    public ManaFinito(string msg) : base(msg) { }
}

if (costo > mana) throw new ManaFinito("mana insufficiente");
```""",
   'try\n{\n    throw new ArgumentException("età negativa");\n}\ncatch (ArgumentException e)\n{\n    Console.WriteLine(e.Message);\n}',
   'Crea l\'eccezione `SaldoInsufficiente` (estende `Exception`, con un costruttore che riceve il messaggio) e la classe `Banca` con `public static int Preleva(int saldo, int importo)`: il nuovo saldo, oppure lancia `SaldoInsufficiente("saldo insufficiente")`.',
   'class SaldoInsufficiente : Exception\n{\n    public SaldoInsufficiente(string msg) : base(msg) { }\n}\n\nclass Banca\n{\n    public static int Preleva(int saldo, int importo)\n    {\n        if (importo > saldo) throw new SaldoInsufficiente("saldo insufficiente");\n        return saldo - importo;\n    }\n}\n',
   'eq("prelievo", Banca.Preleva(100, 30), 70);\nstring msg = null;\ntry\n{\n    Banca.Preleva(10, 50);\n}\ncatch (SaldoInsufficiente e)\n{\n    msg = e.Message;\n}\neq("errore", msg, "saldo insufficiente");',
   ['`class SaldoInsufficiente : Exception { public SaldoInsufficiente(string msg) : base(msg) { } }`', '`throw new SaldoInsufficiente("saldo insufficiente");`'], start='// scrivi qui l\'eccezione e la classe Banca\n'),
], B('Boss: lo zoo polimorfico', 'Nello zoo ogni animale fa a modo suo.', [
   ('Crea la classe astratta `Animale` (campo `Nome`, costruttore, `abstract string Verso()`, `string Presentati()` → `"NOME fa VERSO"`) e le figlie `Gatto` (`"miao"`) e `Cane` (`"bau"`).', 'eq("gatto", new Gatto("Micio").Presentati(), "Micio fa miao");\nAnimale a = new Cane("Fido");\neq("cane", a.Verso(), "bau");', ['Le figlie chiamano `: base(nome)`.', '`Presentati` usa `Verso()`.']),
   ('Crea l\'eccezione `AnimaleSconosciuto` (estende `Exception`) e la classe `Zoo` con `public static Animale Crea(string tipo, string nome)`: `"gatto"` o `"cane"`, altrimenti lancia `AnimaleSconosciuto`.', 'eq("crea", Zoo.Crea("gatto", "Tom").Presentati(), "Tom fa miao");\nbool preso = false;\ntry\n{\n    Zoo.Crea("pesce", "Nemo");\n}\ncatch (AnimaleSconosciuto)\n{\n    preso = true;\n}\ncheck("sconosciuto", preso, "per un tipo sconosciuto serve AnimaleSconosciuto");', ['Un `switch` con `_ => throw new AnimaleSconosciuto(...)`.', 'Il costruttore dell\'eccezione chiama `: base(msg)`.']),
   ('Aggiungi a `Zoo` `public static List<Animale> CreaTutti(List<string> tipi)`: crea gli animali (nomi `"A1"`, `"A2"`…, numerati solo quelli validi) saltando i tipi sconosciuti.', 'var z = Zoo.CreaTutti(new List<string> { "gatto", "pesce", "cane" });\neq("quanti", z.Count, 2);\neq("secondo", z[1].Presentati(), "A2 fa bau");', ['Un `try`/`catch` dentro il ciclo.', 'Il nome usa `r.Count + 1`.']),
 ], 'abstract class Animale\n{\n    public string Nome;\n\n    public Animale(string nome)\n    {\n        Nome = nome;\n    }\n\n    public abstract string Verso();\n\n    public string Presentati() => $"{Nome} fa {Verso()}";\n}\n\nclass Gatto : Animale\n{\n    public Gatto(string nome) : base(nome) { }\n    public override string Verso() => "miao";\n}\n\nclass Cane : Animale\n{\n    public Cane(string nome) : base(nome) { }\n    public override string Verso() => "bau";\n}\n\nclass AnimaleSconosciuto : Exception\n{\n    public AnimaleSconosciuto(string msg) : base(msg) { }\n}\n\nclass Zoo\n{\n    public static Animale Crea(string tipo, string nome)\n    {\n        return tipo switch\n        {\n            "gatto" => new Gatto(nome),\n            "cane" => new Cane(nome),\n            _ => throw new AnimaleSconosciuto(tipo),\n        };\n    }\n\n    public static List<Animale> CreaTutti(List<string> tipi)\n    {\n        var r = new List<Animale>();\n        foreach (string t in tipi)\n        {\n            try\n            {\n                r.Add(Crea(t, "A" + (r.Count + 1)));\n            }\n            catch (AnimaleSconosciuto)\n            {\n                // saltato\n            }\n        }\n        return r;\n    }\n}\n',
   '// scrivi qui le classi\n'))

# ------------------------------------------------------------ 10
sec('C# moderno', 'enum, generics, lambda, LINQ, null', [
 L('01-enum', 'Costanti con nome: enum',
   """Un `enum` è un tipo con un numero fisso di valori, che sotto sono numeri (0, 1, 2…):

```csharp
enum Direzione { Nord, Est, Sud, Ovest }

var d = Direzione.Est;
(int)d                          // 1
(Direzione)(((int)d + 1) % 4)   // Sud
```""",
   'enum Semaforo { Rosso, Giallo, Verde }\nConsole.WriteLine((int)Semaforo.Verde);',
   'Dato `enum Direzione { Nord, Est, Sud, Ovest }`, nella classe `Bussola` scrivi `Destra(Direzione d)` e `Opposta(Direzione d)`.',
   'enum Direzione { Nord, Est, Sud, Ovest }\n\nclass Bussola\n{\n    public static Direzione Destra(Direzione d) => (Direzione)(((int)d + 1) % 4);\n\n    public static Direzione Opposta(Direzione d) => (Direzione)(((int)d + 2) % 4);\n}\n',
   'eq("nord → est", Bussola.Destra(Direzione.Nord), Direzione.Est);\neq("ovest → nord", Bussola.Destra(Direzione.Ovest), Direzione.Nord);\neq("opposta", Bussola.Opposta(Direzione.Est), Direzione.Ovest);',
   ['Converti in `int`, fai il calcolo, riconverti in `Direzione`.', '`(Direzione)(((int)d + 1) % 4)`'], start='enum Direzione { Nord, Est, Sud, Ovest }\n\nclass Bussola\n{\n    // scrivi qui Destra e Opposta\n}\n'),
 L('02-generics', 'Generics',
   """I **generics** rendono una classe o un metodo valido per qualsiasi tipo, indicato tra `< >` (come `List<string>`):

```csharp
class Scatola<T>
{
    T contenuto;
    public Scatola(T c) { contenuto = c; }
    public T Apri() => contenuto;
}

public static T Primo<T>(List<T> v) => v[0];
```""",
   'class Coppia<A, B>\n{\n    public A Primo;\n    public B Secondo;\n}',
   'Crea la classe generica `Pila<T>` con `Metti(T x)`, `T Togli()` (l\'ultimo messo), `bool Vuota()` e la proprietà `Quanti`, usando una `List<T>` privata.',
   'class Pila<T>\n{\n    readonly List<T> dati = new List<T>();\n\n    public int Quanti => dati.Count;\n\n    public void Metti(T x) => dati.Add(x);\n\n    public T Togli()\n    {\n        T x = dati[dati.Count - 1];\n        dati.RemoveAt(dati.Count - 1);\n        return x;\n    }\n\n    public bool Vuota() => dati.Count == 0;\n}\n',
   'var p = new Pila<int>();\np.Metti(1);\np.Metti(2);\np.Metti(3);\neq("quanti", p.Quanti, 3);\neq("ultimo", p.Togli(), 3);\nvar s = new Pila<string>();\ns.Metti("a");\neq("string", s.Togli(), "a");\neq("vuota", s.Vuota(), true);',
   ['`class Pila<T> { readonly List<T> dati = new List<T>(); ... }`', '`public int Quanti => dati.Count;`'], start='class Pila<T>\n{\n    // scrivi qui\n}\n'),
 L('03-lambda', 'Lambda',
   """Una **lambda** è una funzione scritta al volo: `x => x * 2`. Si salva in un `Func<...>` (l'ultimo tipo è il risultato) o si passa ad altri metodi:

```csharp
Func<int, int> doppio = x => x * 2;
doppio(5);    // 10
Func<string, bool> lunga = s => s.Length > 5;
parole.Sort((a, b) => a.Length - b.Length);
```""",
   'Func<int, int> quadrato = x => x * x;\nConsole.WriteLine(quadrato(9));',
   'Nella classe `Lambda` completa `PerLunghezza(List<string> v)` (una copia ordinata per lunghezza e, a parità, alfabetica, con `Sort` e una lambda) e `Moltiplicatore(int k)` che restituisce un `Func<int, int>`.',
   cls('Lambda', 'public static List<string> PerLunghezza(List<string> v)\n{\n    var r = new List<string>(v);\n    r.Sort((a, b) => a.Length != b.Length ? a.Length - b.Length : string.CompareOrdinal(a, b));\n    return r;\n}\n\npublic static Func<int, int> Moltiplicatore(int k)\n{\n    return x => x * k;\n}'),
   'eq("ordinate", Lambda.PerLunghezza(new List<string> { "orco", "re", "elfo", "su" }), new[] { "re", "su", "elfo", "orco" });\neq("triplo", Lambda.Moltiplicatore(3)(5), 15);',
   ['Copia la lista prima di ordinarla.', '`return x => x * k;`'], start=stub('Lambda', [('List<string> PerLunghezza(List<string> v)', 'v'), ('Func<int, int> Moltiplicatore(int k)', 'null')])),
 L('04-linq', 'LINQ: filtrare e trasformare',
   """**LINQ** elabora le collezioni come in una catena di montaggio:

```csharp
List<int> quadratiPari = numeri
    .Where(n => n % 2 == 0)     // tiene i pari
    .Select(n => n * n)         // li trasforma
    .ToList();                  // raccoglie

int somma = numeri.Sum();
int quanti = parole.Count(p => p.Length > 3);
```""",
   'var v = new List<int> { 1, 2, 3, 4 };\nConsole.WriteLine(string.Join(" ", v.Where(x => x > 2)));',
   'Nella classe `Flussi` completa `LunghezzeLunghe(List<string> parole)` (le lunghezze delle parole con più di 3 lettere) e `SommaQuadrati(List<int> v)`, usando LINQ.',
   cls('Flussi', 'public static List<int> LunghezzeLunghe(List<string> parole)\n{\n    return parole.Where(p => p.Length > 3).Select(p => p.Length).ToList();\n}\n\npublic static int SommaQuadrati(List<int> v)\n{\n    return v.Sum(x => x * x);\n}'),
   'eq("lunghe", Flussi.LunghezzeLunghe(new List<string> { "re", "drago", "elfo", "su" }), new[] { 5, 4 });\neq("quadrati", Flussi.SommaQuadrati(new List<int> { 1, 2, 3 }), 14);\neq("vuota", Flussi.SommaQuadrati(new List<int>()), 0);',
   ['`.Where(...)` poi `.Select(p => p.Length)` poi `.ToList()`.', '`v.Sum(x => x * x)`'], start=stub('Flussi', [('List<int> LunghezzeLunghe(List<string> parole)', 'null'), ('int SommaQuadrati(List<int> v)', '-1')])),
 L('05-linq-ordina', 'LINQ: ordinare e raggruppare',
   """```csharp
parole.OrderBy(p => p.Length).ThenBy(p => p)     // ordina
voti.OrderByDescending(v => v)
parole.GroupBy(p => p[0])                        // gruppi con .Key
parole.Distinct()                                // senza doppioni
parole.First(p => p.StartsWith("a"))
```""",
   'var g = new[] { "Ada", "Bob", "Alan" }.GroupBy(n => n[0]);\nforeach (var gr in g) Console.WriteLine(gr.Key + ": " + gr.Count());',
   'Nella classe `Flussi` completa `Classifica(Dictionary<string, int> punti)`: i nomi per punti decrescenti (a parità, alfabetico) e `ContaIniziali(List<string> nomi)` → `Dictionary<char, int>` con `GroupBy` e `ToDictionary`.',
   cls('Flussi', 'public static List<string> Classifica(Dictionary<string, int> punti)\n{\n    return punti.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key, StringComparer.Ordinal).Select(kv => kv.Key).ToList();\n}\n\npublic static Dictionary<char, int> ContaIniziali(List<string> nomi)\n{\n    return nomi.GroupBy(n => n[0]).ToDictionary(g => g.Key, g => g.Count());\n}'),
   "eq(\"classifica\", Flussi.Classifica(new Dictionary<string, int> { [\"Bob\"] = 5, [\"Zoe\"] = 9, [\"Ada\"] = 9 }), new[] { \"Ada\", \"Zoe\", \"Bob\" });\nvar c = Flussi.ContaIniziali(new List<string> { \"Ada\", \"Bob\", \"Alan\" });\neq(\"A\", c['A'], 2);\neq(\"B\", c['B'], 1);",
   ['`.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key)`', '`.GroupBy(n => n[0]).ToDictionary(g => g.Key, g => g.Count())`'], start=stub('Flussi', [('List<string> Classifica(Dictionary<string, int> punti)', 'null'), ('Dictionary<char, int> ContaIniziali(List<string> nomi)', 'null')])),
 L('06-null', 'Valori che mancano: null',
   """`null` vuol dire "nessun valore". C# ha operatori comodi per gestirlo:

```csharp
string nome = null;
nome ?? "anonimo"        // "anonimo": il valore di riserva
nome?.Length             // null invece di un errore
int? n = null;           // un int che può mancare
n ?? 0                   // 0
parole.FirstOrDefault(p => p.StartsWith("z"))   // null se nessuna
```""",
   'string s = null;\nConsole.WriteLine(s?.Length ?? -1);',
   'Nella classe `Ricerca` completa `PrimoLungo(List<string> v, int min)`: la prima parola lunga almeno `min`, oppure `"nessuna"` (usa `FirstOrDefault` e `??`), e `Lunghezza(string s)`: la lunghezza oppure 0 se `s` è `null` (usa `?.` e `??`).',
   cls('Ricerca', 'public static string PrimoLungo(List<string> v, int min)\n{\n    return v.FirstOrDefault(p => p.Length >= min) ?? "nessuna";\n}\n\npublic static int Lunghezza(string s)\n{\n    return s?.Length ?? 0;\n}'),
   'eq("trovata", Ricerca.PrimoLungo(new List<string> { "re", "drago", "elfo" }, 4), "drago");\neq("nessuna", Ricerca.PrimoLungo(new List<string> { "re" }, 4), "nessuna");\neq("testo", Ricerca.Lunghezza("pixel"), 5);\neq("null", Ricerca.Lunghezza(null), 0);',
   ['`v.FirstOrDefault(p => p.Length >= min) ?? "nessuna"`', '`s?.Length ?? 0`'], start=stub('Ricerca', [('string PrimoLungo(List<string> v, int min)', 'v[0]'), ('int Lunghezza(string s)', 's.Length')])),
], B('Boss: il Re di .NET', 'L\'ultimo boss di C# usa tutto il linguaggio moderno.', [
   ('Crea il record `Giocatore(string Nome, int Punti)` e la classe `Torneo` con `public static List<string> Classifica(List<Giocatore> v)`: i nomi per punti decrescenti (a parità, alfabetico), con LINQ.', 'eq("classifica", Torneo.Classifica(new List<Giocatore> { new("Bob", 5), new("Zoe", 9), new("Ada", 9) }), new[] { "Ada", "Zoe", "Bob" });', ['`.OrderByDescending(g => g.Punti).ThenBy(g => g.Nome)`', 'Poi `.Select(g => g.Nome).ToList()`.']),
   ('Aggiungi `Migliore(List<Giocatore> v)` (il giocatore con più punti, `null` se la lista è vuota) e `Media(List<Giocatore> v)` (0 se vuota).', 'eq("migliore", Torneo.Migliore(new List<Giocatore> { new("Bob", 5), new("Ada", 9) })?.Nome, "Ada");\neq("vuoto", Torneo.Migliore(new List<Giocatore>()), null);\neq("media", Torneo.Media(new List<Giocatore> { new("a", 4), new("b", 6) }), 5.0);\neq("media vuota", Torneo.Media(new List<Giocatore>()), 0.0);', ['`.OrderByDescending(g => g.Punti).FirstOrDefault()`', '`v.Count == 0 ? 0 : v.Average(g => g.Punti)`']),
   ('Aggiungi `Promossi(List<Giocatore> v, int soglia)`: i nomi di chi ha almeno la soglia, nell\'ordine originale.', 'eq("promossi", Torneo.Promossi(new List<Giocatore> { new("Ada", 9), new("Bob", 3), new("Cid", 6) }, 6), new[] { "Ada", "Cid" });', ['`.Where(g => g.Punti >= soglia)`', '`.Select(g => g.Nome).ToList()`']),
 ], 'record Giocatore(string Nome, int Punti);\n\nclass Torneo\n{\n    public static List<string> Classifica(List<Giocatore> v)\n    {\n        return v.OrderByDescending(g => g.Punti).ThenBy(g => g.Nome, StringComparer.Ordinal).Select(g => g.Nome).ToList();\n    }\n\n    public static Giocatore Migliore(List<Giocatore> v)\n    {\n        return v.OrderByDescending(g => g.Punti).FirstOrDefault();\n    }\n\n    public static double Media(List<Giocatore> v)\n    {\n        return v.Count == 0 ? 0 : v.Average(g => g.Punti);\n    }\n\n    public static List<string> Promossi(List<Giocatore> v, int soglia)\n    {\n        return v.Where(g => g.Punti >= soglia).Select(g => g.Nome).ToList();\n    }\n}\n',
   '// scrivi qui il record Giocatore e la classe Torneo\n'))
