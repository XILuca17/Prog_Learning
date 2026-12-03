# Corso di C++: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'cpp'
S = []


def prog(body='', main='', incs=('iostream',)):
    """Un programma completo: include, corpo e main."""
    inc = ''.join(f'#include <{i}>\n' for i in incs)
    m = ''.join('    ' + l + '\n' if l else '\n' for l in main.split('\n')) if main else ''
    b = body.strip('\n') + '\n\n' if body else ''
    return f'{inc}\n{b}int main() {{\n{m}    return 0;\n}}\n'


COMMENT = prog(main='// scrivi qui').rstrip('\n')


def stub(sigs, main, incs=('iostream',), extra=''):
    """Codice iniziale: funzioni vuote (firma, valore restituito) da completare."""
    body = '\n\n'.join(f'{s} {{\n    // scrivi qui\n' + (f'    return {z};\n' if z else '') + '}' for s, z in sigs)
    return prog((extra.strip('\n') + '\n\n' if extra else '') + body, main, incs)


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


VI = 'std::vector<int>'
VS = 'std::vector<std::string>'

# ------------------------------------------------------------ 1
sec('Primi passi', 'cout, variabili e auto, divisione, string, const', [
 O('01-cout', 'Il primo programma',
   """In C++ si stampa con `std::cout` e l'operatore `<<`, che "spinge" i valori verso l'output. `'\\n'` (o `std::endl`) va a capo. Serve `#include <iostream>`.

```cpp
#include <iostream>

int main() {
    std::cout << "Ciao!" << '\\n';
    std::cout << "Punti: " << 42 << '\\n';
    return 0;
}
```""",
   'std::cout << "Benvenuto in PixelCode\\n";',
   'Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice).',
   prog(main='std::cout << "Ciao, mondo!" << \'\\n\';\nstd::cout << "Il risultato è " << 3 * 7 << \'\\n\';'),
   'Ciao, mondo!\nIl risultato è 21',
   ['Puoi concatenare più `<<` di fila.', 'Ricorda di andare a capo con `\'\\n\'`.']),
 O('02-variabili', 'Variabili e auto',
   """Ogni variabile ha un tipo: `int`, `double`, `bool`, `char`, `std::string`… Con `auto` il compilatore lo **deduce** dal valore:

```cpp
int vite = 3;
auto oro = 50;        // int
auto nome = std::string("Ada");
vite -= 1;
```""",
   'int oro = 50;\noro += 10;\nstd::cout << oro << \'\\n\';',
   'Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.',
   prog(main='auto monete = 20;\nmonete += 15;\nmonete *= 2;\nstd::cout << "Monete: " << monete << \'\\n\';'),
   'Monete: 70',
   ['`int monete = 20;` (o `auto`).', '`std::cout << "Monete: " << monete << \'\\n\';`']),
 L('03-divisione', 'Divisione intera e double',
   """Tra due `int`, `/` è una divisione **intera** e `%` dà il resto. Per avere la virgola serve un `double`; la conversione si fa con `static_cast<double>(x)`:

```cpp
int a = 7, b = 2;
a / b                          // 3
a % b                          // 1
static_cast<double>(a) / b     // 3.5
```""",
   'std::cout << 17 / 5 << " " << 17 % 5 << " " << 17 / 5.0 << \'\\n\';',
   'Completa `double media(int a, int b)`: la media con la virgola.',
   prog('double media(int a, int b) {\n    return static_cast<double>(a + b) / 2;\n}', 'std::cout << media(3, 4) << \'\\n\';'),
   'eq("3 e 4", media(3, 4), 3.5);\neq("2 e 4", media(2, 4), 3.0);',
   ['`static_cast<double>(a + b) / 2`', 'Oppure dividi per `2.0`.'], start=stub([('double media(int a, int b)', '0')], 'std::cout << media(3, 4) << \'\\n\';')),
 L('04-string', 'Il tipo std::string',
   """`std::string` (da `<string>`) è un testo comodo: si unisce con `+`, si confronta con `==` e conosce la sua lunghezza con `.size()`. `std::to_string` trasforma un numero in testo.

```cpp
std::string nome = "Ada";
std::string saluto = "Ciao " + nome + "!";
saluto.size()          // 9
"lv" + std::to_string(7)
```""",
   'std::string s = "Pixel";\ns += "Code";\nstd::cout << s << " " << s.size() << \'\\n\';',
   'Completa `std::string scheda(std::string nome, int livello)` → ad esempio `"Luna (lv 4)"`.',
   prog('std::string scheda(std::string nome, int livello) {\n    return nome + " (lv " + std::to_string(livello) + ")";\n}', 'std::cout << scheda("Luna", 4) << \'\\n\';', ('iostream', 'string')),
   'eq("Luna", scheda("Luna", 4), std::string("Luna (lv 4)"));\neq("Bob", scheda("Bob", 10), std::string("Bob (lv 10)"));',
   ['Unisci i pezzi con `+`.', '`std::to_string(livello)`'], start=stub([('std::string scheda(std::string nome, int livello)', '""')], 'std::cout << scheda("Luna", 4) << \'\\n\';', ('iostream', 'string'))),
 L('05-const', 'Costanti: const e constexpr',
   """`const` rende una variabile non modificabile. `constexpr` va oltre: il valore è calcolato **mentre si compila**.

```cpp
const int vita_max = 100;
constexpr int secondi_giorno = 24 * 60 * 60;
```""",
   'constexpr double pi = 3.14159;\nstd::cout << 2 * pi << \'\\n\';',
   'Dichiara `constexpr int SECONDI_ORA = 3600;` e completa `int secondi(int ore, int minuti)`.',
   prog('constexpr int SECONDI_ORA = 3600;\n\nint secondi(int ore, int minuti) {\n    return ore * SECONDI_ORA + minuti * 60;\n}', 'std::cout << secondi(1, 30) << \'\\n\';'),
   'eq("costante", SECONDI_ORA, 3600);\neq("1h30", secondi(1, 30), 5400);\neq("0h1", secondi(0, 1), 60);',
   ['`constexpr int SECONDI_ORA = 3600;` fuori dalle funzioni.', 'Un minuto sono 60 secondi.'], start=stub([('int secondi(int ore, int minuti)', '0')], 'std::cout << secondi(1, 30) << \'\\n\';')),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera; `std::cout` stampa i `double` senza zeri inutili (`3.0` diventa `3`); `true` si stampa come `1`.',
   'std::cout << 7 / 2.0 << \'\\n\';',
   prog(main='int x = 7, y = 2;\nstd::cout << x / y << \'\\n\';\nstd::cout << x % y << \'\\n\';\nstd::cout << static_cast<double>(x) / y << \'\\n\';\nstd::cout << 6.0 / 2 << \'\\n\';\nstd::cout << (x > y) << \'\\n\';\nstd::cout << x << y << \'\\n\';'),
   ['`6.0 / 2` vale 3 e si stampa `3`.', 'L\'ultima riga non mette spazi tra i numeri.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Scrivi `int totale(int prezzo, int quantita)`.', 'eq("totale", totale(12, 5), 60);', ['`return prezzo * quantita;`', 'Il tipo restituito è `int`.']),
   ('Scrivi `double prezzo_scontato(int prezzo, int sconto)` (sconto in percentuale).', 'eq("20%", prezzo_scontato(50, 20), 40.0);\neq("15%", prezzo_scontato(10, 15), 8.5);', ['`prezzo * (100 - sconto) / 100.0`', 'Usa `100.0` per la virgola.']),
   ('Scrivi `std::string scontrino(int quantita, int prezzo)` → `"5 pozioni x 12 = 60"`.', 'eq("scontrino", scontrino(5, 12), std::string("5 pozioni x 12 = 60"));', ['`std::to_string` per ogni numero.', 'Riusa `totale`.']),
 ], prog('int totale(int prezzo, int quantita) {\n    return prezzo * quantita;\n}\n\ndouble prezzo_scontato(int prezzo, int sconto) {\n    return prezzo * (100 - sconto) / 100.0;\n}\n\nstd::string scontrino(int quantita, int prezzo) {\n    return std::to_string(quantita) + " pozioni x " + std::to_string(prezzo) + " = " + std::to_string(totale(prezzo, quantita));\n}', 'std::cout << scontrino(5, 12) << \'\\n\';', ('iostream', 'string')),
   prog('// scrivi qui le funzioni', 'std::cout << "negozio aperto\\n";', ('iostream', 'string'))))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'bool, if, else if, && || !, ternario, switch', [
 L('01-bool', 'Vero o falso: bool',
   """I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `bool`: `true` o `false`.

```cpp
int vite = 0;
bool sconfitto = vite == 0;   // true
```""",
   'std::cout << std::boolalpha << (5 > 3) << \'\\n\';',
   'Completa `bool sconfitto(int vite)`: vero se le vite sono 0 o meno.',
   prog('bool sconfitto(int vite) {\n    return vite <= 0;\n}', 'std::cout << sconfitto(0) << \'\\n\';'),
   'eq("0 vite", sconfitto(0), true);\neq("3 vite", sconfitto(3), false);\neq("-1", sconfitto(-1), true);',
   ['`return vite <= 0;`', 'Il confronto è già un `bool`.'], start=stub([('bool sconfitto(int vite)', 'false')], 'std::cout << sconfitto(0) << \'\\n\';')),
 L('02-if', 'Se... altrimenti: if ed else',
   """```cpp
if (punti >= 100) {
    std::cout << "Superato!\\n";
} else {
    std::cout << "Riprova\\n";
}
```""",
   'int eta = 15;\nif (eta >= 18) std::cout << "maggiorenne\\n";\nelse std::cout << "minorenne\\n";',
   'Completa `std::string segno(int n)`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.',
   prog('std::string segno(int n) {\n    if (n > 0) {\n        return "positivo";\n    } else {\n        return "non positivo";\n    }\n}', 'std::cout << segno(5) << \'\\n\';', ('iostream', 'string')),
   'eq("5", segno(5), std::string("positivo"));\neq("-2", segno(-2), std::string("non positivo"));\neq("0", segno(0), std::string("non positivo"));',
   ['La condizione è `n > 0`.', 'Due `return`, uno per ramo.'], start=stub([('std::string segno(int n)', '""')], 'std::cout << segno(5) << \'\\n\';', ('iostream', 'string'))),
 L('03-else-if', 'Più casi: else if',
   """```cpp
if (voto >= 9) return "ottimo";
else if (voto >= 6) return "sufficiente";
return "insufficiente";
```""",
   'int t = 18;\nif (t > 25) std::cout << "caldo\\n";\nelse if (t > 15) std::cout << "mite\\n";\nelse std::cout << "freddo\\n";',
   'Completa `std::string rango(int punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   prog('std::string rango(int punti) {\n    if (punti >= 90) return "oro";\n    else if (punti >= 70) return "argento";\n    else if (punti >= 50) return "bronzo";\n    return "nessuno";\n}', 'std::cout << rango(75) << \'\\n\';', ('iostream', 'string')),
   'eq("95", rango(95), std::string("oro"));\neq("70", rango(70), std::string("argento"));\neq("55", rango(55), std::string("bronzo"));\neq("10", rango(10), std::string("nessuno"));',
   ['Parti dalla soglia più alta.', 'L\'ultimo `return` copre il resto.'], start=stub([('std::string rango(int punti)', '""')], 'std::cout << rango(75) << \'\\n\';', ('iostream', 'string'))),
 L('04-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non). In C++ si possono scrivere anche `and`, `or`, `not`.

```cpp
if (eta >= 12 && biglietto) { ... }
```""",
   'bool pioggia = false;\nstd::cout << !pioggia << \'\\n\';',
   'Completa `bool puo_entrare(int eta, bool biglietto)`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   prog('bool puo_entrare(int eta, bool biglietto) {\n    return (eta >= 12 && biglietto) || eta >= 65;\n}', 'std::cout << puo_entrare(14, true) << \'\\n\';'),
   'eq("ragazzo con biglietto", puo_entrare(14, true), true);\neq("ragazzo senza", puo_entrare(14, false), false);\neq("bambino", puo_entrare(8, true), false);\neq("anziano", puo_entrare(70, false), true);',
   ['Due casi uniti da `||`.', 'Restituisci direttamente l\'espressione.'], start=stub([('bool puo_entrare(int eta, bool biglietto)', 'false')], 'std::cout << puo_entrare(14, true) << \'\\n\';')),
 L('05-ternario', 'L\'operatore ternario',
   """`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`:

```cpp
int max = a > b ? a : b;
std::string s = n % 2 == 0 ? "pari" : "dispari";
```""",
   'int n = 7;\nstd::cout << (n % 2 == 0 ? "pari" : "dispari") << \'\\n\';',
   'Completa `int massimo3(int a, int b, int c)` usando l\'operatore ternario.',
   prog('int massimo3(int a, int b, int c) {\n    int m = a > b ? a : b;\n    return m > c ? m : c;\n}', 'std::cout << massimo3(3, 9, 4) << \'\\n\';'),
   'eq("in mezzo", massimo3(3, 9, 4), 9);\neq("ultimo", massimo3(1, 2, 3), 3);\neq("primo", massimo3(5, 5, -1), 5);',
   ['Prima il massimo tra `a` e `b`.', 'Poi confrontalo con `c`.'], start=stub([('int massimo3(int a, int b, int c)', '0')], 'std::cout << massimo3(3, 9, 4) << \'\\n\';')),
 L('06-switch', 'Scegliere tra tanti: switch',
   """`switch` confronta un intero o un carattere con dei casi; senza `break` si "cade" nel caso dopo:

```cpp
switch (giorno) {
    case 6:
    case 7:
        return "weekend";
    default:
        return "feriale";
}
```""",
   "char c = 'b';\nswitch (c) {\n    case 'a': std::cout << \"A\\n\"; break;\n    default: std::cout << \"?\\n\";\n}",
   'Completa `int valore(char rarita)` con uno `switch`: `\'c\'` (comune) → 1, `\'r\'` (raro) → 5, `\'e\'` o `\'l\'` → 20, altrimenti 0.',
   prog("int valore(char rarita) {\n    switch (rarita) {\n        case 'c':\n            return 1;\n        case 'r':\n            return 5;\n        case 'e':\n        case 'l':\n            return 20;\n        default:\n            return 0;\n    }\n}", "std::cout << valore('r') << '\\n';"),
   "eq(\"comune\", valore('c'), 1);\neq(\"raro\", valore('r'), 5);\neq(\"leggendario\", valore('l'), 20);\neq(\"altro\", valore('x'), 0);",
   ['Più `case` di fila condividono il codice.', 'Con `return` non serve `break`.'], start=stub([('int valore(char rarita)', '-1')], "std::cout << valore('r') << '\\n';")),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `int pedaggio(int eta)`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq("bambino", pedaggio(6), 0);\neq("adulto", pedaggio(30), 5);\neq("10 anni", pedaggio(10), 5);\neq("anziano", pedaggio(70), 2);', ['Una catena di `if` / `else if`.', 'Attenzione ai confini.']),
   ('Scrivi `bool puo_passare(int eta, int monete)`.', 'eq("bastano", puo_passare(30, 5), true);\neq("non bastano", puo_passare(30, 4), false);', ['`return monete >= pedaggio(eta);`', 'Riusa `pedaggio`.']),
   ('Scrivi `std::string messaggio(int eta, int monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.', 'eq("passa", messaggio(30, 9), std::string("Passa pure"));\neq("mancano", messaggio(30, 2), std::string("Ti mancano 3 monete"));', ['Usa `puo_passare`.', '`std::to_string(pedaggio(eta) - monete)`']),
 ], prog('int pedaggio(int eta) {\n    if (eta < 10) return 0;\n    else if (eta >= 65) return 2;\n    return 5;\n}\n\nbool puo_passare(int eta, int monete) {\n    return monete >= pedaggio(eta);\n}\n\nstd::string messaggio(int eta, int monete) {\n    return puo_passare(eta, monete) ? "Passa pure" : "Ti mancano " + std::to_string(pedaggio(eta) - monete) + " monete";\n}', 'std::cout << messaggio(30, 2) << \'\\n\';', ('iostream', 'string')),
   prog('// scrivi qui le funzioni', 'std::cout << "il ponte\\n";', ('iostream', 'string'))))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for, while, vector e range-for, break e continue, annidati', [
 O('01-for', 'Il ciclo for',
   """```cpp
for (int i = 0; i < 3; i++) {
    std::cout << "giro " << i << '\\n';
}
```""",
   'for (int i = 1; i <= 3; i++) std::cout << i * 10 << \'\\n\';',
   'Stampa i numeri da 1 a 5, uno per riga.',
   prog(main='for (int i = 1; i <= 5; i++) {\n    std::cout << i << \'\\n\';\n}'),
   '1\n2\n3\n4\n5',
   ['`for (int i = 1; i <= 5; i++)`', 'Ricorda l\'a capo.']),
 L('02-accumulatore', 'Accumulare un risultato',
   """```cpp
int totale = 0;
for (int i = 1; i <= 3; i++) totale += i;   // 6
```""",
   'long long p = 1;\nfor (int i = 1; i <= 10; i++) p *= i;\nstd::cout << p << \'\\n\';',
   'Completa `int somma_pari(int n)`: la somma dei pari da 2 a n.',
   prog('int somma_pari(int n) {\n    int totale = 0;\n    for (int i = 2; i <= n; i += 2) totale += i;\n    return totale;\n}', 'std::cout << somma_pari(10) << \'\\n\';'),
   'eq("fino a 10", somma_pari(10), 30);\neq("fino a 7", somma_pari(7), 12);\neq("fino a 1", somma_pari(1), 0);',
   ['Parti da `totale = 0` e da `i = 2`.', 'Il passo è `i += 2`.'], start=stub([('int somma_pari(int n)', '-1')], 'std::cout << somma_pari(10) << \'\\n\';')),
 L('03-while', 'Finché è vero: while',
   """```cpp
int n = 1;
while (n < 100) n *= 2;
```""",
   'int vite = 3;\nwhile (vite > 0) {\n    std::cout << vite << \'\\n\';\n    vite--;\n}',
   'Completa `int anni_per_raddoppio(double soldi)`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?',
   prog('int anni_per_raddoppio(double soldi) {\n    double obiettivo = soldi * 2;\n    int anni = 0;\n    while (soldi < obiettivo) {\n        soldi *= 1.1;\n        anni++;\n    }\n    return anni;\n}', 'std::cout << anni_per_raddoppio(100) << \'\\n\';'),
   'eq("da 100", anni_per_raddoppio(100), 8);\neq("da 1", anni_per_raddoppio(1), 8);',
   ['Salva l\'obiettivo prima del ciclo.', '`while (soldi < obiettivo)`'], start=stub([('int anni_per_raddoppio(double soldi)', '0')], 'std::cout << anni_per_raddoppio(100) << \'\\n\';')),
 L('04-vector', 'Liste: vector e range-for',
   """`std::vector` (da `<vector>`) è una lista che può crescere. Il **range-for** la scorre elemento per elemento:

```cpp
std::vector<int> voti = {7, 9, 6};
voti.push_back(8);           // aggiunge in fondo
voti.size()                  // 4
for (int v : voti) {
    std::cout << v << '\\n';
}
```""",
   'std::vector<std::string> zaino = {"spada", "mappa"};\nzaino.push_back("pozione");\nfor (const auto &o : zaino) std::cout << o << \'\\n\';',
   'Completa `int quanti_sopra(std::vector<int> v, int soglia)`: quanti elementi superano la soglia (usa un range-for).',
   prog('int quanti_sopra(std::vector<int> v, int soglia) {\n    int c = 0;\n    for (int x : v) {\n        if (x > soglia) c++;\n    }\n    return c;\n}', 'std::cout << quanti_sopra({3, 8, 12}, 5) << \'\\n\';', ('iostream', 'vector')),
   'eq("sopra 5", quanti_sopra({3, 8, 12, 5, 6}, 5), 3);\neq("nessuno", quanti_sopra({1, 2}, 9), 0);\neq("vuoto", quanti_sopra({}, 0), 0);',
   ['`for (int x : v)`', 'Un contatore che aumenta se `x > soglia`.'], start=stub([('int quanti_sopra(std::vector<int> v, int soglia)', '-1')], 'std::cout << quanti_sopra({3, 8, 12}, 5) << \'\\n\';', ('iostream', 'vector'))),
 L('05-break-continue', 'break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro dopo""",
   'for (int i = 1; i <= 10; i++) {\n    if (i % 2 == 0) continue;\n    if (i > 7) break;\n    std::cout << i << \' \';\n}',
   'Completa `int primo_multiplo(std::vector<int> v, int k)`: il primo multiplo di k, oppure -1. Usa `break` (o `return`) appena lo trovi.',
   prog('int primo_multiplo(std::vector<int> v, int k) {\n    int trovato = -1;\n    for (int x : v) {\n        if (x % k == 0) {\n            trovato = x;\n            break;\n        }\n    }\n    return trovato;\n}', 'std::cout << primo_multiplo({3, 14, 21}, 7) << \'\\n\';', ('iostream', 'vector')),
   'eq("multiplo di 7", primo_multiplo({3, 14, 21}, 7), 14);\neq("nessuno", primo_multiplo({1, 2, 4}, 3), -1);',
   ['Salva il numero e poi `break`.', 'Parti da `trovato = -1`.'], start=stub([('int primo_multiplo(std::vector<int> v, int k)', '0')], 'std::cout << primo_multiplo({3, 14, 21}, 7) << \'\\n\';', ('iostream', 'vector'))),
 L('06-annidati', 'Cicli annidati',
   """```cpp
for (int r = 1; r <= 2; r++) {
    for (int c = 1; c <= 3; c++) std::cout << r * c << ' ';
    std::cout << '\\n';
}
```""",
   'for (int i = 1; i <= 3; i++) {\n    for (int j = 0; j < i; j++) std::cout << \'*\';\n    std::cout << \'\\n\';\n}',
   'Completa `std::vector<int> tabellina(int n)`: i prodotti `i * j` per i e j da 1 a n (prima tutti quelli con i = 1…).',
   prog('std::vector<int> tabellina(int n) {\n    std::vector<int> r;\n    for (int i = 1; i <= n; i++) {\n        for (int j = 1; j <= n; j++) r.push_back(i * j);\n    }\n    return r;\n}', 'std::cout << tabellina(3).size() << \'\\n\';', ('iostream', 'vector')),
   f'eq("n = 2", tabellina(2), {VI}{{1, 2, 2, 4}});\neq("n = 3", tabellina(3).size(), size_t(9));',
   ['Parti da un vector vuoto.', 'Due `for` annidati con `push_back(i * j)`.'], start=stub([('std::vector<int> tabellina(int n)', '{}')], 'std::cout << tabellina(3).size() << \'\\n\';', ('iostream', 'vector'))),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `long long fattoriale(int n)`.', 'eq("5!", fattoriale(5), 120LL);\neq("0!", fattoriale(0), 1LL);\neq("15!", fattoriale(15), 1307674368000LL);', ['Accumulatore che parte da 1.', '`for (int i = 2; i <= n; i++)`']),
   ('Scrivi `std::vector<int> pari_fino(int n)`: i pari da 2 a n.', f'eq("fino a 10", pari_fino(10), {VI}{{2, 4, 6, 8, 10}});\neq("fino a 1", pari_fino(1).size(), size_t(0));', ['`for (int i = 2; i <= n; i += 2)`', '`push_back`']),
   ('Scrivi `std::string quadrato(int n)`: n righe di n `#` separate da `"\\n"` (senza a capo finale).', 'eq("2", quadrato(2), std::string("##\\n##"));\neq("0", quadrato(0), std::string(""));', ['`std::string(n, \'#\')` crea n cancelletti.', 'Aggiungi `"\\n"` solo tra le righe.']),
 ], prog('long long fattoriale(int n) {\n    long long r = 1;\n    for (int i = 2; i <= n; i++) r *= i;\n    return r;\n}\n\nstd::vector<int> pari_fino(int n) {\n    std::vector<int> r;\n    for (int i = 2; i <= n; i += 2) r.push_back(i);\n    return r;\n}\n\nstd::string quadrato(int n) {\n    std::string s;\n    for (int r = 0; r < n; r++) {\n        if (r > 0) s += "\\n";\n        s += std::string(n, \'#\');\n    }\n    return s;\n}', 'std::cout << quadrato(3) << \'\\n\';', ('iostream', 'string', 'vector')),
   prog('// scrivi qui le funzioni', 'std::cout << "la torre\\n";', ('iostream', 'string', 'vector'))))

# ------------------------------------------------------------ 4
sec('Funzioni', 'funzioni, overloading, parametri predefiniti, riferimenti, const &, ricorsione', [
 L('01-funzioni', 'Definire una funzione',
   """```cpp
int area(int base, int altezza) {
    return base * altezza;
}
```

I parametri normali sono **copie** dei valori passati.""",
   'int doppio(int n) { return n * 2; }',
   'Scrivi `int perimetro(int base, int altezza)` per un rettangolo.',
   prog('int perimetro(int base, int altezza) {\n    return 2 * (base + altezza);\n}', 'std::cout << perimetro(3, 4) << \'\\n\';'),
   'eq("3x4", perimetro(3, 4), 14);\neq("1x1", perimetro(1, 1), 4);',
   ['`int perimetro(int base, int altezza) { ... }`', '`return 2 * (base + altezza);`'], start=prog('// scrivi qui la funzione perimetro', 'std::cout << "rettangoli\\n";')),
 L('02-overloading', 'Stesso nome, tipi diversi: overloading',
   """In C++ più funzioni possono avere lo **stesso nome** se i parametri sono diversi: il compilatore sceglie quella giusta (*overloading*).

```cpp
int doppio(int x) { return x * 2; }
std::string doppio(std::string s) { return s + s; }

doppio(4);        // 8
doppio("ah");     // "ahah"
```""",
   'double area(double r) { return 3.14 * r * r; }\ndouble area(double b, double h) { return b * h; }',
   'Scrivi tre versioni di `descrivi`: `std::string descrivi(int n)` → `"intero 5"`, `std::string descrivi(double d)` → `"decimale"` e `std::string descrivi(bool b)` → `"vero"` o `"falso"`.',
   prog('std::string descrivi(int n) {\n    return "intero " + std::to_string(n);\n}\n\nstd::string descrivi(double d) {\n    return "decimale";\n}\n\nstd::string descrivi(bool b) {\n    return b ? "vero" : "falso";\n}', 'std::cout << descrivi(5) << \'\\n\';', ('iostream', 'string')),
   'eq("int", descrivi(5), std::string("intero 5"));\neq("double", descrivi(2.5), std::string("decimale"));\neq("bool", descrivi(true), std::string("vero"));\neq("falso", descrivi(false), std::string("falso"));',
   ['Tre funzioni con lo stesso nome e parametri di tipo diverso.', '`std::to_string(n)` per l\'intero.'], start=prog('// scrivi qui le tre funzioni descrivi', 'std::cout << "overloading\\n";', ('iostream', 'string'))),
 L('03-default', 'Parametri predefiniti',
   """Un parametro può avere un valore **predefinito**, usato se chi chiama non lo passa. Vanno messi in fondo:

```cpp
std::string saluta(std::string nome, std::string saluto = "Ciao") {
    return saluto + " " + nome;
}
saluta("Ada");          // "Ciao Ada"
saluta("Ada", "Ehi");   // "Ehi Ada"
```""",
   'int potenza(int b, int e = 2) {\n    int r = 1;\n    for (int i = 0; i < e; i++) r *= b;\n    return r;\n}',
   'Scrivi `double prezzo_finale(double prezzo, int sconto = 0)` (sconto in percentuale).',
   prog('double prezzo_finale(double prezzo, int sconto = 0) {\n    return prezzo * (100 - sconto) / 100;\n}', 'std::cout << prezzo_finale(50) << \'\\n\';'),
   'eq("senza sconto", prezzo_finale(50), 50.0);\neq("20%", prezzo_finale(50, 20), 40.0);',
   ['`int sconto = 0` tra i parametri.', '`prezzo` è già `double`: la divisione ha la virgola.'], start=prog('// scrivi qui la funzione prezzo_finale', 'std::cout << "listino\\n";')),
 L('04-riferimenti', 'Riferimenti: modificare l\'originale',
   """Un **riferimento** (`int &`) è un altro nome per una variabile esistente. Un parametro per riferimento permette alla funzione di **modificare** la variabile di chi chiama, senza puntatori:

```cpp
void azzera(int &n) {
    n = 0;
}
int x = 5;
azzera(x);   // ora x vale 0
```""",
   'void raddoppia(int &n) { n *= 2; }',
   'Scrivi `void scambia(int &a, int &b)`.',
   prog('void scambia(int &a, int &b) {\n    int t = a;\n    a = b;\n    b = t;\n}', 'int x = 1, y = 2;\nscambia(x, y);\nstd::cout << x << " " << y << \'\\n\';'),
   'int x = 1, y = 2;\nscambia(x, y);\neq("x", x, 2);\neq("y", y, 1);',
   ['`void scambia(int &a, int &b)`', 'Una variabile d\'appoggio. (Esiste anche `std::swap`!)'], start=stub([('void scambia(int &a, int &b)', None)], 'int x = 1, y = 2;\nscambia(x, y);\nstd::cout << x << " " << y << \'\\n\';')),
 L('05-const-ref', 'Passare senza copiare: const &',
   """Passare un `vector` o una `string` per valore li **copia** tutti: lento! Con `const &` la funzione li legge senza copiarli e senza poterli modificare. È il modo normale di passare oggetti grandi.

```cpp
int somma(const std::vector<int> &v) {
    int s = 0;
    for (int x : v) s += x;
    return s;
}
```""",
   'std::size_t lunghezza(const std::string &s) { return s.size(); }',
   'Scrivi `double media(const std::vector<double> &v)` (0 se vuoto) e `void normalizza(std::vector<double> &v)` che divide ogni elemento per il massimo (v non vuoto, massimo > 0).',
   prog('double media(const std::vector<double> &v) {\n    if (v.empty()) return 0;\n    double s = 0;\n    for (double x : v) s += x;\n    return s / v.size();\n}\n\nvoid normalizza(std::vector<double> &v) {\n    double m = v[0];\n    for (double x : v) if (x > m) m = x;\n    for (double &x : v) x /= m;\n}', 'std::cout << media({1, 2, 6}) << \'\\n\';', ('iostream', 'vector')),
   'eq("media", media({1, 2, 6}), 3.0);\neq("vuoto", media({}), 0.0);\nstd::vector<double> v = {2, 4, 8};\nnormalizza(v);\neq("v[0]", v[0], 0.25);\neq("v[2]", v[2], 1.0);',
   ['`v.empty()` dice se è vuoto.', 'Per modificare nel range-for: `for (double &x : v)`.'], start=stub([('double media(const std::vector<double> &v)', '-1'), ('void normalizza(std::vector<double> &v)', None)], 'std::cout << media({1, 2, 6}) << \'\\n\';', ('iostream', 'vector'))),
 L('06-ricorsione', 'Ricorsione',
   """Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un caso base:

```cpp
int fattoriale(int n) {
    if (n <= 1) return 1;
    return n * fattoriale(n - 1);
}
```""",
   'int somma(int n) { return n == 0 ? 0 : n + somma(n - 1); }',
   'Scrivi `int fib(int n)` ricorsiva (0, 1, 1, 2, 3, 5, 8…).',
   prog('int fib(int n) {\n    if (n < 2) return n;\n    return fib(n - 1) + fib(n - 2);\n}', 'std::cout << fib(10) << \'\\n\';'),
   'eq("fib 0", fib(0), 0);\neq("fib 1", fib(1), 1);\neq("fib 10", fib(10), 55);\neq("fib 20", fib(20), 6765);',
   ['Casi base: `n < 2` → `n`.', '`fib(n - 1) + fib(n - 2)`'], start=stub([('int fib(int n)', '-1')], 'std::cout << fib(10) << \'\\n\';')),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni.', [
   ('Scrivi `double converti(double gradi, char verso = \'F\')`: se verso è `\'F\'` da Celsius a Fahrenheit (× 9 / 5 + 32), se è `\'C\'` il contrario.', "eq(\"37 C\", converti(37), 98.6);\neq(\"212 F\", converti(212, 'C'), 100.0);", ['Un `if` sul verso.', 'Il contrario: `(gradi - 32) * 5 / 9`.']),
   ('Scrivi `void min_max(const std::vector<int> &v, int &min, int &max)` (v non vuoto).', 'int lo = 0, hi = 0;\nmin_max({3, 9, 1, 7}, lo, hi);\neq("minimo", lo, 1);\neq("massimo", hi, 9);', ['Parti da `min = max = v[0];`', 'I riferimenti scrivono nelle variabili di chi chiama.']),
   ('Scrivi `int mcd(int a, int b)` ricorsiva (Euclide).', 'eq("12 e 18", mcd(12, 18), 6);\neq("17 e 5", mcd(17, 5), 1);\neq("con 0", mcd(7, 0), 7);', ['Caso base `b == 0`.', '`return mcd(b, a % b);`']),
 ], prog("double converti(double gradi, char verso = 'F') {\n    if (verso == 'F') return gradi * 9 / 5 + 32;\n    return (gradi - 32) * 5 / 9;\n}\n\nvoid min_max(const std::vector<int> &v, int &min, int &max) {\n    min = max = v[0];\n    for (int x : v) {\n        if (x < min) min = x;\n        if (x > max) max = x;\n    }\n}\n\nint mcd(int a, int b) {\n    if (b == 0) return a;\n    return mcd(b, a % b);\n}", 'std::cout << mcd(12, 18) << \'\\n\';', ('iostream', 'vector')),
   prog('// scrivi qui le funzioni', 'std::cout << "alchimia\\n";', ('iostream', 'vector'))))

# ------------------------------------------------------------ 5
sec('Stringhe', 'size e indici, substr e find, caratteri, stringstream, stoi e to_string', [
 L('01-indici', 'Lettere e pezzi',
   """```cpp
std::string s = "pixel";
s[0]            // 'p'
s.back()        // 'l'
s.size()        // 5
s.substr(1, 3)  // "ixe" (da 1, lunghi 3)
s.substr(3)     // "el" (da 3 alla fine)
```""",
   'std::string n = "Leonardo";\nstd::cout << n.substr(0, 3) << n.size() << \'\\n\';',
   'Scrivi `std::string codice(const std::string &nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   prog('std::string codice(const std::string &nome) {\n    return nome.substr(0, 3) + nome.substr(nome.size() - 2);\n}', 'std::cout << codice("Leonardo") << \'\\n\';', ('iostream', 'string')),
   'eq("Leonardo", codice("Leonardo"), std::string("Leodo"));\neq("Pixel", codice("Pixel"), std::string("Pixel"));',
   ['Le prime 3: `nome.substr(0, 3)`.', 'Le ultime 2: `nome.substr(nome.size() - 2)`.'], start=stub([('std::string codice(const std::string &nome)', '""')], 'std::cout << codice("Leonardo") << \'\\n\';', ('iostream', 'string'))),
 L('02-find', 'Cercare: find',
   """`s.find(x)` restituisce la posizione della prima occorrenza, oppure la costante speciale `std::string::npos` se non c'è:

```cpp
std::string s = "banana";
s.find("nan")              // 2
s.find("x") == std::string::npos   // true
s.find('a', 2)             // 3 (cerca da 2 in poi)
```""",
   'std::string f = "il drago rosso";\nif (f.find("drago") != std::string::npos) std::cout << "trovato\\n";',
   'Scrivi `int conta(const std::string &testo, const std::string &parola)`: quante volte compare `parola` (anche sovrapposta: in `"aaa"` la parola `"aa"` compare 2 volte).',
   prog('int conta(const std::string &testo, const std::string &parola) {\n    int n = 0;\n    std::size_t pos = testo.find(parola);\n    while (pos != std::string::npos) {\n        n++;\n        pos = testo.find(parola, pos + 1);\n    }\n    return n;\n}', 'std::cout << conta("banana", "an") << \'\\n\';', ('iostream', 'string')),
   'eq("an", conta("banana", "an"), 2);\neq("sovrapposte", conta("aaa", "aa"), 2);\neq("nessuna", conta("ciao", "x"), 0);',
   ['Un ciclo che continua finché `find` non dà `npos`.', 'La ricerca successiva parte da `pos + 1`.'], start=stub([('int conta(const std::string &testo, const std::string &parola)', '-1')], 'std::cout << conta("banana", "an") << \'\\n\';', ('iostream', 'string'))),
 L('03-caratteri', 'Lavorare sui caratteri',
   """Un range-for su una stringa dà i suoi caratteri (`char`). Le funzioni di `<cctype>` li riconoscono e trasformano: `std::isdigit`, `std::isalpha`, `std::toupper`, `std::tolower`. Con `char &` si modificano sul posto:

```cpp
std::string s = "ciao";
for (char &c : s) c = std::toupper(c);   // "CIAO"
```""",
   'std::string s = "R2-D2";\nint cifre = 0;\nfor (char c : s) if (std::isdigit(c)) cifre++;\nstd::cout << cifre << \'\\n\';',
   'Scrivi `std::string titolo(std::string s)`: maiuscola la prima lettera di ogni parola, minuscole le altre (`"il DRAGO rosso"` → `"Il Drago Rosso"`).',
   prog('std::string titolo(std::string s) {\n    bool inizio = true;\n    for (char &c : s) {\n        if (c == \' \') {\n            inizio = true;\n        } else {\n            c = inizio ? std::toupper(c) : std::tolower(c);\n            inizio = false;\n        }\n    }\n    return s;\n}', 'std::cout << titolo("il DRAGO rosso") << \'\\n\';', ('cctype', 'iostream', 'string')),
   'eq("frase", titolo("il DRAGO rosso"), std::string("Il Drago Rosso"));\neq("spazi", titolo("  bit  farm"), std::string("  Bit  Farm"));',
   ['Una variabile `inizio` dice se sei all\'inizio di una parola.', 'Il parametro è una copia: puoi modificarlo e restituirlo.'], start=stub([('std::string titolo(std::string s)', 's')], 'std::cout << titolo("il DRAGO rosso") << \'\\n\';', ('cctype', 'iostream', 'string'))),
 L('04-stringstream', 'Spezzare in parole: stringstream',
   """Uno `std::istringstream` (da `<sstream>`) legge da una stringa come se fosse l'input: con `>>` estrae una parola alla volta, saltando gli spazi.

```cpp
std::istringstream in("il gatto nero");
std::string parola;
while (in >> parola) {
    std::cout << parola << '\\n';
}
```""",
   'std::istringstream in("3 4");\nint a, b;\nin >> a >> b;\nstd::cout << a + b << \'\\n\';',
   'Scrivi `std::vector<std::string> parole(const std::string &frase)`.',
   prog('std::vector<std::string> parole(const std::string &frase) {\n    std::istringstream in(frase);\n    std::vector<std::string> r;\n    std::string p;\n    while (in >> p) r.push_back(p);\n    return r;\n}', 'std::cout << parole("a b c").size() << \'\\n\';', ('iostream', 'sstream', 'string', 'vector')),
   f'eq("tre", parole("il drago rosso"), {VS}{{"il", "drago", "rosso"}});\neq("spazi", parole("  ciao   mondo "), {VS}{{"ciao", "mondo"}});\neq("vuota", parole("").size(), size_t(0));',
   ['`std::istringstream in(frase);`', '`while (in >> p) r.push_back(p);`'], start=stub([('std::vector<std::string> parole(const std::string &frase)', '{}')], 'std::cout << parole("a b c").size() << \'\\n\';', ('iostream', 'sstream', 'string', 'vector'))),
 L('05-numeri', 'Testo e numeri: stoi e to_string',
   """- `std::stoi("42")` → 42 (`std::stod` per i decimali)
- `std::to_string(7)` → `"7"`

Attenzione: `stoi` su un testo che non è un numero lancia un'eccezione (qui disattivate: il programma si fermerebbe). Meglio controllare prima con `std::isdigit`.""",
   'std::cout << std::stoi("12") * 2 << " " << std::to_string(3) + "!" << \'\\n\';',
   'Scrivi `int somma_numeri(const std::string &frase)`: somma le parole fatte **solo di cifre**, ignorando le altre.',
   prog('bool solo_cifre(const std::string &s) {\n    if (s.empty()) return false;\n    for (char c : s) if (!std::isdigit(c)) return false;\n    return true;\n}\n\nint somma_numeri(const std::string &frase) {\n    std::istringstream in(frase);\n    std::string p;\n    int t = 0;\n    while (in >> p) {\n        if (solo_cifre(p)) t += std::stoi(p);\n    }\n    return t;\n}', 'std::cout << somma_numeri("3 mele e 4 pere") << \'\\n\';', ('cctype', 'iostream', 'sstream', 'string')),
   'eq("frase", somma_numeri("3 mele e 4 pere"), 7);\neq("misti", somma_numeri("10 x2 5"), 15);\neq("niente", somma_numeri("ciao"), 0);',
   ['Una funzione d\'aiuto che controlla ogni carattere con `std::isdigit`.', 'Solo allora `std::stoi(p)`.'], start=stub([('int somma_numeri(const std::string &frase)', '-1')], 'std::cout << somma_numeri("3 mele e 4 pere") << \'\\n\';', ('cctype', 'iostream', 'sstream', 'string'))),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `std::string acronimo(const std::string &frase)`: le iniziali maiuscole delle parole.', 'eq("PNG", acronimo("portable network graphics"), std::string("PNG"));\neq("spazi", acronimo("  ciao  mondo "), std::string("CM"));', ['Leggi le parole con un `istringstream`.', '`std::toupper(p[0])`']),
   ('Scrivi `bool palindroma(const std::string &s)`: ignora spazi e maiuscole.', 'eq("Anna", palindroma("Anna"), true);\neq("frase", palindroma("I topi non avevano nipoti"), true);\neq("no", palindroma("pixel"), false);', ['Costruisci una stringa pulita in minuscolo senza spazi.', 'Confrontala con la sua copia rovesciata: `std::string(p.rbegin(), p.rend())`.']),
   ('Scrivi `std::string censura(std::string frase, const std::string &parola)`: ogni occorrenza diventa tanti `*`.', 'eq("bug", censura("un bug e un altro bug", "bug"), std::string("un *** e un altro ***"));\neq("niente", censura("tutto ok", "bug"), std::string("tutto ok"));', ['Cerca con `find` in un ciclo.', '`frase.replace(pos, parola.size(), std::string(parola.size(), \'*\'))`']),
 ], prog('std::string acronimo(const std::string &frase) {\n    std::istringstream in(frase);\n    std::string p, r;\n    while (in >> p) r += static_cast<char>(std::toupper(p[0]));\n    return r;\n}\n\nbool palindroma(const std::string &s) {\n    std::string p;\n    for (char c : s) if (c != \' \') p += static_cast<char>(std::tolower(c));\n    return p == std::string(p.rbegin(), p.rend());\n}\n\nstd::string censura(std::string frase, const std::string &parola) {\n    std::size_t pos = frase.find(parola);\n    while (pos != std::string::npos) {\n        frase.replace(pos, parola.size(), std::string(parola.size(), \'*\'));\n        pos = frase.find(parola, pos + parola.size());\n    }\n    return frase;\n}', 'std::cout << acronimo("portable network graphics") << \'\\n\';', ('cctype', 'iostream', 'sstream', 'string')),
   prog('// scrivi qui le funzioni', 'std::cout << "pergamene\\n";', ('cctype', 'iostream', 'sstream', 'string'))))

# ------------------------------------------------------------ 6
sec('Contenitori', 'vector a fondo, map, contare, set, pair, optional', [
 L('01-vector', 'vector a fondo',
   """Altre operazioni utili:

```cpp
std::vector<int> v = {4, 8, 15};
v.front(); v.back();     // primo e ultimo
v.pop_back();            // toglie l'ultimo
v.insert(v.begin(), 1);  // inserisce in testa
v.erase(v.begin() + 1);  // toglie il secondo
v.empty();               // è vuoto?
```""",
   'std::vector<int> v = {1, 2, 3};\nv.pop_back();\nv.insert(v.begin(), 0);\nfor (int x : v) std::cout << x << \' \';',
   'Scrivi `std::string turno(std::vector<std::string> &coda, const std::string &nuovo)`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.',
   prog('std::string turno(std::vector<std::string> &coda, const std::string &nuovo) {\n    coda.push_back(nuovo);\n    std::string primo = coda.front();\n    coda.erase(coda.begin());\n    return primo;\n}', 'std::vector<std::string> c = {"Ada"};\nstd::cout << turno(c, "Bob") << \'\\n\';', ('iostream', 'string', 'vector')),
   f'{VS} c = {{"Ada", "Bob"}};\neq("esce il primo", turno(c, "Cid"), std::string("Ada"));\neq("coda aggiornata", c, {VS}{{"Bob", "Cid"}});',
   ['Salva `coda.front()` prima di toglierlo.', '`coda.erase(coda.begin());`'], start=stub([('std::string turno(std::vector<std::string> &coda, const std::string &nuovo)', '""')], 'std::vector<std::string> c = {"Ada"};\nstd::cout << turno(c, "Bob") << \'\\n\';', ('iostream', 'string', 'vector'))),
 L('02-map', 'Dizionari: std::map',
   """`std::map` (da `<map>`) associa chiavi e valori, **ordinati per chiave**:

```cpp
std::map<std::string, int> prezzi = {{"spada", 50}};
prezzi["arco"] = 70;           // aggiunge o modifica
prezzi.count("mela")           // 0: non c'è
for (const auto &[nome, p] : prezzi) {
    std::cout << nome << ": " << p << '\\n';   // in ordine alfabetico
}
```

Attenzione: leggere `prezzi["mela"]` la **crea** con valore 0! Per controllare si usa `count` o `find`.""",
   'std::map<std::string, std::string> capitali = {{"Italia", "Roma"}};\nstd::cout << capitali["Italia"] << \'\\n\';',
   'Scrivi `int prezzo(const std::map<std::string, int> &listino, const std::string &oggetto)`: il prezzo oppure -1 se manca. (Con un `const map` si usa `find` o `at`.)',
   prog('int prezzo(const std::map<std::string, int> &listino, const std::string &oggetto) {\n    auto it = listino.find(oggetto);\n    if (it == listino.end()) return -1;\n    return it->second;\n}', 'std::cout << prezzo({{"spada", 50}}, "spada") << \'\\n\';', ('iostream', 'map', 'string')),
   'std::map<std::string, int> l = {{"spada", 50}, {"sasso", 0}};\neq("presente", prezzo(l, "spada"), 50);\neq("gratis", prezzo(l, "sasso"), 0);\neq("assente", prezzo(l, "arco"), -1);\neq("non creato", l.size(), size_t(2));',
   ['`auto it = listino.find(oggetto);`', 'Se `it == listino.end()` non c\'è; altrimenti il valore è `it->second`.'], start=stub([('int prezzo(const std::map<std::string, int> &listino, const std::string &oggetto)', '0')], 'std::cout << prezzo({{"spada", 50}}, "spada") << \'\\n\';', ('iostream', 'map', 'string'))),
 L('03-contare', 'Contare con una map',
   """Visto che `m[chiave]` crea la chiave con valore 0, contare è facilissimo:

```cpp
std::map<char, int> c;
for (char l : std::string("mamma")) c[l]++;
// c['m'] == 3, c['a'] == 2
```""",
   'std::map<std::string, int> c;\nfor (auto p : {"a", "b", "a"}) c[p]++;\nstd::cout << c["a"] << \'\\n\';',
   'Scrivi `std::map<std::string, int> conta_parole(const std::string &frase)`.',
   prog('std::map<std::string, int> conta_parole(const std::string &frase) {\n    std::map<std::string, int> c;\n    std::istringstream in(frase);\n    std::string p;\n    while (in >> p) c[p]++;\n    return c;\n}', 'std::cout << conta_parole("a b a")["a"] << \'\\n\';', ('iostream', 'map', 'sstream', 'string')),
   'auto c = conta_parole("il gatto e il topo");\neq("il", c["il"], 2);\neq("gatto", c["gatto"], 1);\neq("chiavi", c.size(), size_t(4));',
   ['Leggi le parole con un `istringstream`.', '`c[p]++`'], start=stub([('std::map<std::string, int> conta_parole(const std::string &frase)', '{}')], 'std::cout << conta_parole("a b a")["a"] << \'\\n\';', ('iostream', 'map', 'sstream', 'string'))),
 L('04-set', 'Insiemi: std::set',
   """Uno `std::set` (da `<set>`) contiene valori **senza doppioni**, sempre ordinati:

```cpp
std::set<int> s = {3, 1, 3, 2};   // {1, 2, 3}
s.insert(5);
s.count(2)     // 1: c'è
s.size()       // 4
```""",
   'std::set<char> lettere;\nfor (char c : std::string("mamma")) lettere.insert(c);\nstd::cout << lettere.size() << \'\\n\';',
   'Scrivi `std::vector<std::string> unici(const std::vector<std::string> &v)`: gli elementi senza doppioni, in ordine alfabetico (passa da un set).',
   prog('std::vector<std::string> unici(const std::vector<std::string> &v) {\n    std::set<std::string> s(v.begin(), v.end());\n    return std::vector<std::string>(s.begin(), s.end());\n}', 'std::cout << unici({"b", "a", "b"}).size() << \'\\n\';', ('iostream', 'set', 'string', 'vector')),
   f'eq("unici", unici({{"mappa", "corda", "mappa", "arco"}}), {VS}{{"arco", "corda", "mappa"}});\neq("vuoto", unici({{}}).size(), size_t(0));',
   ['Un set si può costruire da due iteratori: `std::set<std::string> s(v.begin(), v.end());`', 'E un vector dal set allo stesso modo.'], start=stub([('std::vector<std::string> unici(const std::vector<std::string> &v)', '{}')], 'std::cout << unici({"b", "a", "b"}).size() << \'\\n\';', ('iostream', 'set', 'string', 'vector'))),
 L('05-pair', 'Coppie: pair e structured binding',
   """`std::pair` tiene due valori: `.first` e `.second`. Con lo **structured binding** (`auto [a, b] = ...`) si spacchettano:

```cpp
std::pair<std::string, int> p = {"Ada", 9};
auto [nome, voto] = p;

std::pair<int, int> divmod(int a, int b) {
    return {a / b, a % b};
}
```""",
   'std::pair<int, int> p = {3, 4};\nauto [x, y] = p;\nstd::cout << x + y << \'\\n\';',
   'Scrivi `std::pair<int, int> min_max(const std::vector<int> &v)` (v non vuoto).',
   prog('std::pair<int, int> min_max(const std::vector<int> &v) {\n    int lo = v[0], hi = v[0];\n    for (int x : v) {\n        if (x < lo) lo = x;\n        if (x > hi) hi = x;\n    }\n    return {lo, hi};\n}', 'auto [lo, hi] = min_max({3, 9, 1});\nstd::cout << lo << " " << hi << \'\\n\';', ('iostream', 'utility', 'vector')),
   'auto [lo, hi] = min_max({3, 9, 1, 7});\neq("minimo", lo, 1);\neq("massimo", hi, 9);',
   ['Calcola minimo e massimo con un ciclo.', '`return {lo, hi};`'], start=stub([('std::pair<int, int> min_max(const std::vector<int> &v)', '{0, 0}')], 'auto [lo, hi] = min_max({3, 9, 1});\nstd::cout << lo << " " << hi << \'\\n\';', ('iostream', 'utility', 'vector'))),
 L('06-optional', 'Forse un valore: optional',
   """`std::optional<T>` (da `<optional>`) contiene **un valore oppure niente** (`std::nullopt`). È il modo moderno di dire "potrei non trovarlo":

```cpp
std::optional<int> trova(const std::vector<int> &v, int x) {
    for (int i = 0; i < (int)v.size(); i++)
        if (v[i] == x) return i;
    return std::nullopt;
}
if (auto pos = trova(v, 7)) {
    std::cout << *pos;   // il valore dentro
}
```""",
   'std::optional<int> o;\nstd::cout << o.has_value() << " " << o.value_or(-1) << \'\\n\';',
   'Scrivi `std::optional<int> primo_negativo(const std::vector<int> &v)`.',
   prog('std::optional<int> primo_negativo(const std::vector<int> &v) {\n    for (int x : v) {\n        if (x < 0) return x;\n    }\n    return std::nullopt;\n}', 'std::cout << primo_negativo({3, -2}).value_or(0) << \'\\n\';', ('iostream', 'optional', 'vector')),
   'auto a = primo_negativo({3, -2, 5, -7});\ncheck("trovato", a.has_value());\nif (a) eq("valore", *a, -2);\ncheck("non trovato", !primo_negativo({1, 2}).has_value(), "senza negativi serve nullopt");',
   ['`return x;` crea un optional pieno.', '`return std::nullopt;` alla fine.'], start=stub([('std::optional<int> primo_negativo(const std::vector<int> &v)', '0')], 'std::cout << primo_negativo({3, -2}).value_or(0) << \'\\n\';', ('iostream', 'optional', 'vector'))),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in contenitori.', [
   ('Scrivi `std::map<char, std::vector<std::string>> per_iniziale(const std::vector<std::string> &nomi)`.', 'auto g = per_iniziale({"Ada", "Bob", "Alan"});\neq("A", g[\'A\'], std::vector<std::string>{"Ada", "Alan"});\neq("B", g[\'B\'].size(), size_t(1));', ['`g[n[0]].push_back(n);`', 'La map crea da sola i vector vuoti.']),
   ('Scrivi `std::string piu_frequente(const std::vector<std::string> &v)` (a parità, il primo in ordine alfabetico; v non vuoto).', 'eq("frequente", piu_frequente({"b", "a", "b", "a", "c"}), std::string("a"));', ['Conta in una `std::map`: è già in ordine alfabetico.', 'Aggiorna il migliore solo se il conteggio è **strettamente** maggiore.']),
   ('Scrivi `std::optional<std::string> cerca(const std::map<std::string, std::string> &catalogo, const std::string &codice)`.', 'std::map<std::string, std::string> c = {{"A1", "Odissea"}};\ncheck("trovato", cerca(c, "A1") == std::optional<std::string>("Odissea"));\ncheck("assente", !cerca(c, "Z9").has_value());', ['Usa `find`.', '`return std::nullopt;` se manca.']),
 ], prog('std::map<char, std::vector<std::string>> per_iniziale(const std::vector<std::string> &nomi) {\n    std::map<char, std::vector<std::string>> g;\n    for (const auto &n : nomi) g[n[0]].push_back(n);\n    return g;\n}\n\nstd::string piu_frequente(const std::vector<std::string> &v) {\n    std::map<std::string, int> c;\n    for (const auto &x : v) c[x]++;\n    std::string best;\n    int n = 0;\n    for (const auto &[k, q] : c) {\n        if (q > n) {\n            best = k;\n            n = q;\n        }\n    }\n    return best;\n}\n\nstd::optional<std::string> cerca(const std::map<std::string, std::string> &catalogo, const std::string &codice) {\n    auto it = catalogo.find(codice);\n    if (it == catalogo.end()) return std::nullopt;\n    return it->second;\n}', 'std::cout << piu_frequente({"b", "a", "b"}) << \'\\n\';', ('iostream', 'map', 'optional', 'string', 'vector')),
   prog('// scrivi qui le funzioni', 'std::cout << "biblioteca\\n";', ('iostream', 'map', 'optional', 'string', 'vector'))))

# ------------------------------------------------------------ 7
sec('Lambda e algoritmi', 'sort, lambda, catture, count_if e find_if, transform, accumulate, erase_if', [
 L('01-sort', 'Ordinare: std::sort',
   """`std::sort` (da `<algorithm>`) ordina un intervallo indicato da due **iteratori**: l'inizio e la fine.

```cpp
std::vector<int> v = {5, 2, 9};
std::sort(v.begin(), v.end());              // {2, 5, 9}
std::sort(v.rbegin(), v.rend());            // decrescente
std::reverse(v.begin(), v.end());           // rovescia
```""",
   'std::vector<int> v = {5, 20, 3};\nstd::sort(v.begin(), v.end());\nfor (int x : v) std::cout << x << \' \';',
   'Scrivi `std::vector<int> podio(std::vector<int> punteggi)`: i 3 punteggi più alti dal più alto (il parametro è una copia: puoi ordinarlo).',
   prog('std::vector<int> podio(std::vector<int> punteggi) {\n    std::sort(punteggi.rbegin(), punteggi.rend());\n    punteggi.resize(3);\n    return punteggi;\n}', 'std::cout << podio({40, 90, 10, 70})[0] << \'\\n\';', ('algorithm', 'iostream', 'vector')),
   f'{VI} p = {{40, 90, 10, 70, 85}};\neq("podio", podio(p), {VI}{{90, 85, 70}});\neq("originale intatto", p, {VI}{{40, 90, 10, 70, 85}});',
   ['Ordina al contrario con `rbegin()` e `rend()`.', '`resize(3)` tiene i primi 3.'], start=stub([('std::vector<int> podio(std::vector<int> punteggi)', '{}')], 'std::cout << podio({40, 90, 10, 70}).size() << \'\\n\';', ('algorithm', 'iostream', 'vector'))),
 L('02-lambda', 'Funzioni al volo: lambda',
   """Una **lambda** è una funzione senza nome scritta dove serve: `[](parametri) { corpo }`. Si usa tantissimo con gli algoritmi, ad esempio per ordinare con un criterio:

```cpp
auto doppio = [](int x) { return x * 2; };
doppio(5);   // 10

std::sort(parole.begin(), parole.end(), [](const std::string &a, const std::string &b) {
    return a.size() < b.size();   // a va prima di b?
});
```""",
   'auto quadrato = [](int x) { return x * x; };\nstd::cout << quadrato(9) << \'\\n\';',
   'Scrivi `std::vector<std::string> per_lunghezza(std::vector<std::string> v)`: ordinate per lunghezza e, a parità, in ordine alfabetico.',
   prog('std::vector<std::string> per_lunghezza(std::vector<std::string> v) {\n    std::sort(v.begin(), v.end(), [](const std::string &a, const std::string &b) {\n        if (a.size() != b.size()) return a.size() < b.size();\n        return a < b;\n    });\n    return v;\n}', 'std::cout << per_lunghezza({"orco", "re"})[0] << \'\\n\';', ('algorithm', 'iostream', 'string', 'vector')),
   f'eq("ordinate", per_lunghezza({{"orco", "re", "elfo", "su"}}), {VS}{{"re", "su", "elfo", "orco"}});',
   ['Il terzo argomento di `std::sort` è una lambda che dice se `a` va prima di `b`.', 'A parità di lunghezza: `return a < b;`'], start=stub([('std::vector<std::string> per_lunghezza(std::vector<std::string> v)', 'v')], 'std::cout << per_lunghezza({"orco", "re"})[0] << \'\\n\';', ('algorithm', 'iostream', 'string', 'vector'))),
 L('03-catture', 'Catturare variabili',
   """Tra le quadre si indicano le variabili esterne che la lambda può usare (**cattura**): `[soglia]` per copia, `[&totale]` per riferimento (per modificarla), `[=]` o `[&]` per tutte.

```cpp
int soglia = 5;
auto grande = [soglia](int x) { return x > soglia; };

int totale = 0;
auto aggiungi = [&totale](int x) { totale += x; };
```""",
   'int k = 3;\nauto per_k = [k](int x) { return x * k; };\nstd::cout << per_k(4) << \'\\n\';',
   'Scrivi `std::function<int(int)> moltiplicatore(int k)` che restituisce una lambda che moltiplica per k. (`std::function`, da `<functional>`, è il tipo di "una funzione da int a int".)',
   prog('std::function<int(int)> moltiplicatore(int k) {\n    return [k](int x) { return x * k; };\n}', 'std::cout << moltiplicatore(3)(5) << \'\\n\';', ('functional', 'iostream')),
   'auto triplo = moltiplicatore(3);\neq("triplo", triplo(5), 15);\neq("doppio", moltiplicatore(2)(21), 42);',
   ['`return [k](int x) { return x * k; };`', 'Senza `[k]` la lambda non vedrebbe `k`.'], start=stub([('std::function<int(int)> moltiplicatore(int k)', 'nullptr')], 'std::cout << "moltiplicatori\\n";', ('functional', 'iostream'))),
 L('04-count-find', 'Contare e cercare: count_if, find_if',
   """Con una lambda come criterio:

```cpp
int pari = std::count_if(v.begin(), v.end(), [](int x) { return x % 2 == 0; });
auto it = std::find_if(v.begin(), v.end(), [](int x) { return x > 10; });
if (it != v.end()) std::cout << *it;   // il primo > 10
bool tutti = std::all_of(v.begin(), v.end(), [](int x) { return x > 0; });
```""",
   'std::vector<int> v = {1, 2, 3, 4};\nstd::cout << std::count_if(v.begin(), v.end(), [](int x) { return x > 2; }) << \'\\n\';',
   'Scrivi `int quanti_promossi(const std::vector<int> &voti, int soglia)` con `count_if` e `bool tutti_positivi(const std::vector<int> &v)` con `all_of`.',
   prog('int quanti_promossi(const std::vector<int> &voti, int soglia) {\n    return std::count_if(voti.begin(), voti.end(), [soglia](int v) { return v >= soglia; });\n}\n\nbool tutti_positivi(const std::vector<int> &v) {\n    return std::all_of(v.begin(), v.end(), [](int x) { return x > 0; });\n}', 'std::cout << quanti_promossi({5, 6, 8}, 6) << \'\\n\';', ('algorithm', 'iostream', 'vector')),
   'eq("promossi", quanti_promossi({5, 6, 8, 4, 10}, 6), 3);\neq("tutti", tutti_positivi({1, 2, 3}), true);\neq("non tutti", tutti_positivi({1, 0}), false);',
   ['La lambda deve catturare `soglia`.', '`std::all_of(v.begin(), v.end(), ...)`'], start=stub([('int quanti_promossi(const std::vector<int> &voti, int soglia)', '-1'), ('bool tutti_positivi(const std::vector<int> &v)', 'false')], 'std::cout << quanti_promossi({5, 6, 8}, 6) << \'\\n\';', ('algorithm', 'iostream', 'vector'))),
 L('05-transform', 'Trasformare e sommare: transform, accumulate',
   """- `std::transform(da_inizio, da_fine, verso_inizio, funzione)` applica una funzione a ogni elemento
- `std::accumulate(inizio, fine, iniziale)` (da `<numeric>`) somma tutto partendo da `iniziale`

```cpp
std::vector<int> q(v.size());
std::transform(v.begin(), v.end(), q.begin(), [](int x) { return x * x; });
int somma = std::accumulate(v.begin(), v.end(), 0);
```""",
   'std::vector<int> v = {1, 2, 3};\nstd::cout << std::accumulate(v.begin(), v.end(), 0) << \'\\n\';',
   'Scrivi `std::vector<int> lunghezze(const std::vector<std::string> &parole)` con `transform` e `int lettere_totali(const std::vector<std::string> &parole)` con `accumulate` sulle lunghezze.',
   prog('std::vector<int> lunghezze(const std::vector<std::string> &parole) {\n    std::vector<int> r(parole.size());\n    std::transform(parole.begin(), parole.end(), r.begin(), [](const std::string &p) { return (int)p.size(); });\n    return r;\n}\n\nint lettere_totali(const std::vector<std::string> &parole) {\n    std::vector<int> l = lunghezze(parole);\n    return std::accumulate(l.begin(), l.end(), 0);\n}', 'std::cout << lettere_totali({"re", "elfo"}) << \'\\n\';', ('algorithm', 'iostream', 'numeric', 'string', 'vector')),
   f'eq("lunghezze", lunghezze({{"re", "drago", "elfo"}}), {VI}{{2, 5, 4}});\neq("totale", lettere_totali({{"re", "drago", "elfo"}}), 11);\neq("vuoto", lettere_totali({{}}), 0);',
   ['Il vector di destinazione deve già avere la dimensione giusta.', '`std::accumulate(l.begin(), l.end(), 0)`'], start=stub([('std::vector<int> lunghezze(const std::vector<std::string> &parole)', '{}'), ('int lettere_totali(const std::vector<std::string> &parole)', '-1')], 'std::cout << lettere_totali({"re", "elfo"}) << \'\\n\';', ('algorithm', 'iostream', 'numeric', 'string', 'vector'))),
 L('06-erase-if', 'Togliere elementi: std::erase_if',
   """Dal C++20, `std::erase_if(contenitore, criterio)` toglie tutti gli elementi che soddisfano il criterio (e restituisce quanti ne ha tolti):

```cpp
std::vector<int> v = {1, 2, 3, 4};
std::erase_if(v, [](int x) { return x % 2 == 0; });   // {1, 3}
```""",
   'std::vector<int> v = {5, -1, 3, -8};\nstd::erase_if(v, [](int x) { return x < 0; });\nstd::cout << v.size() << \'\\n\';',
   'Scrivi `int pulisci(std::vector<std::string> &v)`: toglie le stringhe vuote e quelle che iniziano con `#`; restituisce quante ne ha tolte.',
   prog('int pulisci(std::vector<std::string> &v) {\n    return std::erase_if(v, [](const std::string &s) { return s.empty() || s[0] == \'#\'; });\n}', 'std::vector<std::string> v = {"a", ""};\nstd::cout << pulisci(v) << \'\\n\';', ('iostream', 'string', 'vector')),
   f'{VS} v = {{"spada", "", "#nota", "arco", "#x"}};\neq("tolte", pulisci(v), 3);\neq("rimaste", v, {VS}{{"spada", "arco"}});',
   ['`std::erase_if(v, [](const std::string &s) { ... })`', 'Controlla prima `s.empty()`, poi `s[0]`.'], start=stub([('int pulisci(std::vector<std::string> &v)', '-1')], 'std::vector<std::string> v = {"a", ""};\nstd::cout << pulisci(v) << \'\\n\';', ('iostream', 'string', 'vector'))),
], B('Boss: il fabbro degli algoritmi', 'Il fabbro forgia con lambda e algoritmi.', [
   ('Scrivi `std::vector<int> filtra(const std::vector<int> &v, const std::function<bool(int)> &f)`: gli elementi per cui f è vera.', f'eq("pari", filtra({{1, 2, 3, 4}}, [](int x) {{ return x % 2 == 0; }}), {VI}{{2, 4}});', ['Un range-for e `push_back` se `f(x)`.', 'Oppure `std::copy_if` con `std::back_inserter`.']),
   ('Scrivi `std::function<int(int)> componi(std::function<int(int)> f, std::function<int(int)> g)`: prima f, poi g.', 'auto h = componi([](int x) { return x + 1; }, [](int x) { return x * 10; });\neq("componi", h(2), 30);', ['La lambda deve catturare `f` e `g`.', '`return [f, g](int x) { return g(f(x)); };`']),
   ('Scrivi `std::vector<std::string> classifica(std::vector<std::pair<std::string, int>> v)`: i nomi ordinati per punti decrescenti (a parità, alfabetico).', 'eq("classifica", classifica({{"Bob", 5}, {"Zoe", 9}, {"Ada", 9}}), std::vector<std::string>{"Ada", "Zoe", "Bob"});', ['`std::sort` con una lambda sulle coppie.', 'Poi raccogli i `.first`.']),
 ], prog('std::vector<int> filtra(const std::vector<int> &v, const std::function<bool(int)> &f) {\n    std::vector<int> r;\n    for (int x : v) if (f(x)) r.push_back(x);\n    return r;\n}\n\nstd::function<int(int)> componi(std::function<int(int)> f, std::function<int(int)> g) {\n    return [f, g](int x) { return g(f(x)); };\n}\n\nstd::vector<std::string> classifica(std::vector<std::pair<std::string, int>> v) {\n    std::sort(v.begin(), v.end(), [](const auto &a, const auto &b) {\n        if (a.second != b.second) return a.second > b.second;\n        return a.first < b.first;\n    });\n    std::vector<std::string> r;\n    for (const auto &[nome, punti] : v) r.push_back(nome);\n    return r;\n}', 'std::cout << classifica({{"Bob", 5}, {"Ada", 9}})[0] << \'\\n\';', ('algorithm', 'functional', 'iostream', 'string', 'utility', 'vector')),
   prog('// scrivi qui le funzioni', 'std::cout << "fucina\\n";', ('algorithm', 'functional', 'iostream', 'string', 'utility', 'vector'))))

# ------------------------------------------------------------ 8
sec('Classi', 'class, costruttori, private e public, metodi const, operatori, static', [
 L('01-class', 'La prima classe',
   """Una **classe** unisce dati (**attributi**) e funzioni (**metodi**). I membri `public` sono usabili da fuori:

```cpp
class Rettangolo {
public:
    int base, altezza;
    int area() const {
        return base * altezza;
    }
};

Rettangolo r{3, 4};
r.area();   // 12
```

`const` dopo i parametri promette che il metodo non modifica l'oggetto.""",
   'struct Punto {\n    int x, y;\n    int somma() const { return x + y; }\n};',
   'Crea la classe `Rettangolo` con attributi pubblici `base` e `altezza` e i metodi `area()`, `perimetro()` e `quadrato()` (bool).',
   prog('class Rettangolo {\npublic:\n    int base, altezza;\n\n    int area() const {\n        return base * altezza;\n    }\n\n    int perimetro() const {\n        return 2 * (base + altezza);\n    }\n\n    bool quadrato() const {\n        return base == altezza;\n    }\n};', 'Rettangolo r{3, 4};\nstd::cout << r.area() << \'\\n\';'),
   'Rettangolo r{3, 4};\neq("area", r.area(), 12);\neq("perimetro", r.perimetro(), 14);\neq("non quadrato", r.quadrato(), false);\nRettangolo q{2, 2};\neq("quadrato", q.quadrato(), true);',
   ['`class Rettangolo { public: int base, altezza; ... };` (attento al `;` finale).', 'I metodi usano direttamente `base` e `altezza`.'], start=prog('// scrivi qui la classe Rettangolo', 'std::cout << "rettangoli\\n";')),
 L('02-costruttore', 'Costruttori',
   """Il **costruttore** ha lo stesso nome della classe e prepara l'oggetto. La **lista di inizializzazione** (dopo `:`) imposta gli attributi:

```cpp
class Eroe {
public:
    std::string nome;
    int vita;
    Eroe(std::string n) : nome(n), vita(100) {}
};

Eroe ada("Ada");   // vita parte da 100
```""",
   'class Moneta {\npublic:\n    int valore;\n    Moneta(int v) : valore(v) {}\n};',
   'Crea la classe `Pozione` con attributi pubblici `nome`, `potenza` e `usata` (bool), e un costruttore `Pozione(std::string nome, int potenza)` che imposta `usata` a `false`.',
   prog('class Pozione {\npublic:\n    std::string nome;\n    int potenza;\n    bool usata;\n\n    Pozione(std::string n, int p) : nome(n), potenza(p), usata(false) {}\n};', 'Pozione p("cura", 20);\nstd::cout << p.nome << \'\\n\';', ('iostream', 'string')),
   'Pozione p("cura", 20);\neq("nome", p.nome, std::string("cura"));\neq("potenza", p.potenza, 20);\neq("non usata", p.usata, false);',
   ['Il costruttore non ha tipo di ritorno.', '`: nome(n), potenza(p), usata(false) {}`'], start=prog('// scrivi qui la classe Pozione', 'std::cout << "pozioni\\n";', ('iostream', 'string'))),
 L('03-private', 'Incapsulamento: private',
   """Gli attributi `private` non sono accessibili da fuori: si cambiano solo attraverso i metodi, che possono **controllare** i valori. Nelle `class` tutto è privato se non si dice altrimenti.

```cpp
class Conto {
    int saldo = 0;          // privato
public:
    int get_saldo() const { return saldo; }
    bool preleva(int x) {
        if (x > saldo) return false;
        saldo -= x;
        return true;
    }
};
```""",
   'class Contatore {\n    int n = 0;\npublic:\n    void incrementa() { n++; }\n    int valore() const { return n; }\n};',
   'Crea la classe `Eroe` con `nome` e `vita` **privati**, il costruttore `Eroe(std::string nome)` (vita 100) e i metodi `get_vita()`, `colpito(int danno)` (vita minima 0) e `cura(int n)` (vita massima 100).',
   prog('class Eroe {\n    std::string nome;\n    int vita;\n\npublic:\n    Eroe(std::string n) : nome(n), vita(100) {}\n\n    int get_vita() const {\n        return vita;\n    }\n\n    void colpito(int danno) {\n        vita = std::max(vita - danno, 0);\n    }\n\n    void cura(int n) {\n        vita = std::min(vita + n, 100);\n    }\n};', 'Eroe e("Ada");\ne.colpito(30);\nstd::cout << e.get_vita() << \'\\n\';', ('algorithm', 'iostream', 'string')),
   'Eroe e("Ada");\ne.colpito(30);\neq("colpo", e.get_vita(), 70);\ne.cura(50);\neq("massimo 100", e.get_vita(), 100);\ne.colpito(500);\neq("minimo 0", e.get_vita(), 0);',
   ['Metti gli attributi prima di `public:`.', '`std::max` e `std::min` (da `<algorithm>`) tengono i limiti.'], start=prog('// scrivi qui la classe Eroe', 'std::cout << "eroi\\n";', ('algorithm', 'iostream', 'string'))),
 L('04-operatori', 'Operatori su misura',
   """Si possono definire gli operatori per le proprie classi: `+`, `==`, `<`… e anche `<<` per stampare con `std::cout`.

```cpp
struct Vettore {
    double x, y;
    Vettore operator+(const Vettore &o) const {
        return {x + o.x, y + o.y};
    }
    bool operator==(const Vettore &o) const = default;   // confronta tutti i campi
};

std::ostream &operator<<(std::ostream &out, const Vettore &v) {
    return out << "(" << v.x << ", " << v.y << ")";
}
```""",
   'struct Soldi {\n    int euro;\n    Soldi operator+(const Soldi &o) const { return {euro + o.euro}; }\n};',
   'Crea la struct `Frazione` (`int num, den`) con `operator*` (moltiplica numeratori e denominatori), `operator==` (vero se le frazioni hanno lo stesso valore: `a.num * b.den == b.num * a.den`) e `operator<<` che stampa ad esempio `3/4`.',
   prog('struct Frazione {\n    int num, den;\n\n    Frazione operator*(const Frazione &o) const {\n        return {num * o.num, den * o.den};\n    }\n\n    bool operator==(const Frazione &o) const {\n        return num * o.den == o.num * den;\n    }\n};\n\nstd::ostream &operator<<(std::ostream &out, const Frazione &f) {\n    return out << f.num << "/" << f.den;\n}', 'std::cout << Frazione{1, 2} * Frazione{3, 4} << \'\\n\';', ('iostream', 'sstream')),
   'Frazione a{1, 2}, b{3, 4};\nFrazione c = a * b;\neq("num", c.num, 3);\neq("den", c.den, 8);\ncheck("uguali", Frazione{1, 2} == Frazione{2, 4}, "1/2 e 2/4 sono uguali");\ncheck("diverse", !(a == b), "1/2 e 3/4 sono diverse");\nstd::ostringstream o;\no << b;\neq("stampa", o.str(), std::string("3/4"));',
   ['`Frazione operator*(const Frazione &o) const { return {num * o.num, den * o.den}; }`', '`operator<<` sta fuori dalla struct e restituisce `out`.'], start=prog('// scrivi qui la struct Frazione e i suoi operatori', 'std::cout << "frazioni\\n";', ('iostream', 'sstream'))),
 L('05-static', 'Membri static',
   """Un membro `static` appartiene alla **classe**, non al singolo oggetto: è condiviso da tutti. Si usa ad esempio per contare quanti oggetti sono stati creati:

```cpp
class Mostro {
public:
    static inline int creati = 0;
    Mostro() { creati++; }
};
Mostro a, b;
Mostro::creati   // 2
```""",
   'struct Config {\n    static constexpr int MAX = 10;\n};\nstd::cout << Config::MAX << \'\\n\';',
   'Crea la classe `Biglietto` con un contatore `static inline int prossimo = 1;` e l\'attributo pubblico `numero`: ogni nuovo biglietto prende il numero `prossimo` e lo fa avanzare.',
   prog('class Biglietto {\npublic:\n    static inline int prossimo = 1;\n    int numero;\n\n    Biglietto() : numero(prossimo++) {}\n};', 'std::cout << "biglietteria aperta\\n";'),
   'Biglietto a, b, c;\neq("primo", a.numero, 1);\neq("terzo", c.numero, 3);\neq("prossimo", Biglietto::prossimo, 4);',
   ['`static inline int prossimo = 1;`', 'Nel costruttore: `numero(prossimo++)`.'], start=prog('// scrivi qui la classe Biglietto', 'std::cout << "biglietteria aperta\\n";')),
], B('Boss: l\'arena degli oggetti', 'Nell\'arena combattono oggetti.', [
   ('Crea la classe `Combattente` con `nome`, `vita`, `forza` privati, costruttore `Combattente(std::string nome, int vita, int forza)`, e i metodi `get_vita()`, `get_nome()`, `vivo()` e `subisci(int d)` (vita minima 0).', 'Combattente c("A", 30, 10);\nc.subisci(12);\neq("vita", c.get_vita(), 18);\nc.subisci(100);\neq("minimo 0", c.get_vita(), 0);\neq("sconfitto", c.vivo(), false);', ['Attributi privati e metodi pubblici.', '`vita = std::max(vita - d, 0);`']),
   ('Aggiungi `void colpisci(Combattente &altro) const` e l\'`operator<<` che stampa `"A: 30 PV"`.', 'Combattente a("A", 30, 10), b("B", 15, 4);\na.colpisci(b);\neq("colpo", b.get_vita(), 5);\nstd::ostringstream o;\no << a;\neq("stampa", o.str(), std::string("A: 30 PV"));', ['`altro.subisci(forza);`', '`operator<<` usa i getter.']),
   ('Scrivi `std::string duello(Combattente a, Combattente b)`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", duello(Combattente("Ada", 20, 8), Combattente("Bob", 30, 5)), std::string("Ada"));', ['`while (a.vivo() && b.vivo())`', 'b risponde solo se è vivo.']),
 ], prog('class Combattente {\n    std::string nome;\n    int vita, forza;\n\npublic:\n    Combattente(std::string n, int v, int f) : nome(n), vita(v), forza(f) {}\n\n    int get_vita() const { return vita; }\n    std::string get_nome() const { return nome; }\n    bool vivo() const { return vita > 0; }\n\n    void subisci(int d) {\n        vita = std::max(vita - d, 0);\n    }\n\n    void colpisci(Combattente &altro) const {\n        altro.subisci(forza);\n    }\n};\n\nstd::ostream &operator<<(std::ostream &out, const Combattente &c) {\n    return out << c.get_nome() << ": " << c.get_vita() << " PV";\n}\n\nstd::string duello(Combattente a, Combattente b) {\n    while (a.vivo() && b.vivo()) {\n        a.colpisci(b);\n        if (b.vivo()) b.colpisci(a);\n    }\n    return a.vivo() ? a.get_nome() : b.get_nome();\n}', 'std::cout << duello(Combattente("Ada", 20, 8), Combattente("Bob", 30, 5)) << \'\\n\';', ('algorithm', 'iostream', 'sstream', 'string')),
   prog('// scrivi qui la classe Combattente e le funzioni', 'std::cout << "arena\\n";', ('algorithm', 'iostream', 'sstream', 'string'))))

# ------------------------------------------------------------ 9
sec('Ereditarietà', 'ereditarietà, virtual e override, classi astratte, polimorfismo, distruttori e RAII', [
 L('01-ereditarieta', 'Ereditare da una classe',
   """Con `: public Base` una classe **eredita** attributi e metodi. Il costruttore della figlia chiama quello della madre nella lista di inizializzazione:

```cpp
class Personaggio {
public:
    std::string nome;
    Personaggio(std::string n) : nome(n) {}
    std::string saluta() const { return "Ciao, sono " + nome; }
};

class Mago : public Personaggio {
public:
    int mana;
    Mago(std::string n) : Personaggio(n), mana(50) {}
};
```""",
   'struct Animale { int zampe = 4; };\nstruct Gatto : Animale { bool fa_le_fusa = true; };',
   'Data la classe `Personaggio`, crea `Mago` (pubblicamente derivato) con `mana` (parte da 50) e il metodo `bool incanta(int costo)`: se il mana basta lo toglie e restituisce `true`.',
   prog('class Personaggio {\npublic:\n    std::string nome;\n    Personaggio(std::string n) : nome(n) {}\n    std::string saluta() const { return "Ciao, sono " + nome; }\n};\n\nclass Mago : public Personaggio {\npublic:\n    int mana;\n    Mago(std::string n) : Personaggio(n), mana(50) {}\n\n    bool incanta(int costo) {\n        if (costo > mana) return false;\n        mana -= costo;\n        return true;\n    }\n};', 'Mago m("Merlo");\nstd::cout << m.saluta() << \'\\n\';', ('iostream', 'string')),
   'Mago m("Merlo");\neq("saluta ereditato", m.saluta(), std::string("Ciao, sono Merlo"));\neq("incanta", m.incanta(20), true);\neq("mana", m.mana, 30);\neq("non basta", m.incanta(40), false);',
   ['`class Mago : public Personaggio`', 'Nel costruttore: `: Personaggio(n), mana(50)`.'], start=prog('class Personaggio {\npublic:\n    std::string nome;\n    Personaggio(std::string n) : nome(n) {}\n    std::string saluta() const { return "Ciao, sono " + nome; }\n};\n\n// scrivi qui la classe Mago', 'std::cout << Personaggio("Ada").saluta() << \'\\n\';', ('iostream', 'string'))),
 L('02-virtual', 'Metodi virtual e override',
   """Un metodo `virtual` può essere **ridefinito** dalle figlie (con `override`). Chiamandolo attraverso un riferimento o puntatore alla madre, viene eseguita la versione giusta: è il **polimorfismo**.

```cpp
struct Animale {
    virtual std::string verso() const { return "..."; }
    virtual ~Animale() = default;
};
struct Gatto : Animale {
    std::string verso() const override { return "miao"; }
};

void parla(const Animale &a) { std::cout << a.verso(); }
parla(Gatto{});   // miao
```""",
   'struct A { virtual int f() const { return 1; } };\nstruct B : A { int f() const override { return 2; } };',
   'Data la classe `Nemico` (danno 1), crea `Drago` (danno 10) e `Slime` (danno 1, ma il nome è `"slime"`) che ridefiniscono `danno()` e/o `nome()`, e scrivi `int danno_totale(const std::vector<const Nemico *> &v)`.',
   prog('struct Nemico {\n    virtual int danno() const { return 1; }\n    virtual std::string nome() const { return "nemico"; }\n    virtual ~Nemico() = default;\n};\n\nstruct Drago : Nemico {\n    int danno() const override { return 10; }\n    std::string nome() const override { return "drago"; }\n};\n\nstruct Slime : Nemico {\n    std::string nome() const override { return "slime"; }\n};\n\nint danno_totale(const std::vector<const Nemico *> &v) {\n    int t = 0;\n    for (const Nemico *n : v) t += n->danno();\n    return t;\n}', 'Drago d;\nstd::cout << d.nome() << \'\\n\';', ('iostream', 'string', 'vector')),
   'Drago d;\nSlime s;\nconst Nemico &r = d;\neq("drago virtuale", r.danno(), 10);\neq("nome slime", s.nome(), std::string("slime"));\neq("danno slime", s.danno(), 1);\neq("totale", danno_totale({&d, &s, &d}), 21);',
   ['`int danno() const override { return 10; }`', 'Con un puntatore si usa la freccia: `n->danno()`.'], start=prog('struct Nemico {\n    virtual int danno() const { return 1; }\n    virtual std::string nome() const { return "nemico"; }\n    virtual ~Nemico() = default;\n};\n\n// scrivi qui Drago, Slime e danno_totale', 'std::cout << Nemico().nome() << \'\\n\';', ('iostream', 'string', 'vector'))),
 L('03-astratte', 'Classi astratte',
   """Un metodo **virtuale puro** (`= 0`) non ha corpo: la classe diventa **astratta** (non si possono creare oggetti suoi) e ogni figlia deve implementarlo. È come un'interfaccia.

```cpp
struct Forma {
    virtual double area() const = 0;
    virtual ~Forma() = default;
};
struct Quadrato : Forma {
    double lato;
    Quadrato(double l) : lato(l) {}
    double area() const override { return lato * lato; }
};
```""",
   'struct Suono {\n    virtual std::string emetti() const = 0;\n    virtual ~Suono() = default;\n};',
   'Data la classe astratta `Forma`, crea `Cerchio` (raggio, area `3.14 * r * r`) e `Rett` (base e altezza), con costruttori, e scrivi `double area_totale(const std::vector<const Forma *> &forme)`.',
   prog('struct Forma {\n    virtual double area() const = 0;\n    virtual ~Forma() = default;\n};\n\nstruct Cerchio : Forma {\n    double r;\n    Cerchio(double raggio) : r(raggio) {}\n    double area() const override { return 3.14 * r * r; }\n};\n\nstruct Rett : Forma {\n    double b, h;\n    Rett(double base, double altezza) : b(base), h(altezza) {}\n    double area() const override { return b * h; }\n};\n\ndouble area_totale(const std::vector<const Forma *> &forme) {\n    double t = 0;\n    for (const Forma *f : forme) t += f->area();\n    return t;\n}', 'Rett r(2, 3);\nstd::cout << r.area() << \'\\n\';', ('iostream', 'vector')),
   'Cerchio c(10);\nRett r(2, 3);\neq("cerchio", c.area(), 314.0);\neq("totale", area_totale({&c, &r}), 320.0);\neq("vuoto", area_totale({}), 0.0);',
   ['Ogni figlia implementa `area() const override`.', 'Nel totale: `f->area()`.'], start=prog('struct Forma {\n    virtual double area() const = 0;\n    virtual ~Forma() = default;\n};\n\n// scrivi qui Cerchio, Rett e area_totale', 'std::cout << "forme\\n";', ('iostream', 'vector'))),
 L('04-unique-ptr', 'Possedere oggetti: unique_ptr',
   """Creare oggetti con `new` obbliga a ricordarsi di `delete`. Uno `std::unique_ptr` (da `<memory>`) **possiede** l'oggetto e lo distrugge da solo quando non serve più. Si crea con `std::make_unique`:

```cpp
std::vector<std::unique_ptr<Forma>> forme;
forme.push_back(std::make_unique<Quadrato>(2));
for (const auto &f : forme) std::cout << f->area();
// alla fine del blocco le forme vengono distrutte da sole
```""",
   'auto p = std::make_unique<int>(42);\nstd::cout << *p << \'\\n\';',
   'Con le classi `Nemico`, `Drago` e `Slime` già date, scrivi `std::vector<std::unique_ptr<Nemico>> crea_ondata(int draghi, int slime)` e `int forza(const std::vector<std::unique_ptr<Nemico>> &v)` (somma dei danni).',
   prog('struct Nemico {\n    virtual int danno() const = 0;\n    virtual ~Nemico() = default;\n};\n\nstruct Drago : Nemico {\n    int danno() const override { return 10; }\n};\n\nstruct Slime : Nemico {\n    int danno() const override { return 1; }\n};\n\nstd::vector<std::unique_ptr<Nemico>> crea_ondata(int draghi, int slime) {\n    std::vector<std::unique_ptr<Nemico>> v;\n    for (int i = 0; i < draghi; i++) v.push_back(std::make_unique<Drago>());\n    for (int i = 0; i < slime; i++) v.push_back(std::make_unique<Slime>());\n    return v;\n}\n\nint forza(const std::vector<std::unique_ptr<Nemico>> &v) {\n    int t = 0;\n    for (const auto &n : v) t += n->danno();\n    return t;\n}', 'std::cout << forza(crea_ondata(1, 2)) << \'\\n\';', ('iostream', 'memory', 'vector')),
   'auto o = crea_ondata(2, 3);\neq("quanti", o.size(), size_t(5));\neq("forza", forza(o), 23);\neq("vuota", forza(crea_ondata(0, 0)), 0);',
   ['`v.push_back(std::make_unique<Drago>());`', 'Un `unique_ptr` non si copia: scorrilo con `const auto &`.'], start=stub([('std::vector<std::unique_ptr<Nemico>> crea_ondata(int draghi, int slime)', '{}'), ('int forza(const std::vector<std::unique_ptr<Nemico>> &v)', '-1')], 'std::cout << forza(crea_ondata(1, 2)) << \'\\n\';', ('iostream', 'memory', 'vector'), extra='struct Nemico {\n    virtual int danno() const = 0;\n    virtual ~Nemico() = default;\n};\n\nstruct Drago : Nemico {\n    int danno() const override { return 10; }\n};\n\nstruct Slime : Nemico {\n    int danno() const override { return 1; }\n};')),
 O('05-raii', 'Distruttori e RAII',
   """Il **distruttore** (`~NomeClasse()`) viene chiamato **automaticamente** quando un oggetto esce dal suo blocco. È la base del **RAII**: chi acquisisce una risorsa (memoria, file…) la rilascia nel distruttore, così non ci si dimentica mai. Gli oggetti si distruggono in ordine **inverso** rispetto alla creazione.

```cpp
struct Torcia {
    Torcia() { std::cout << "accesa\\n"; }
    ~Torcia() { std::cout << "spenta\\n"; }
};
{
    Torcia t;
}   // qui: "spenta"
```""",
   'struct Log {\n    std::string n;\n    Log(std::string s) : n(s) { std::cout << "inizio " << n << \'\\n\'; }\n    ~Log() { std::cout << "fine " << n << \'\\n\'; }\n};',
   'Crea la struct `Porta` con un costruttore che riceve il nome e stampa `apro NOME` e un distruttore che stampa `chiudo NOME`. Nel `main`, dentro un blocco `{ }`, crea `Porta a("A");` e `Porta b("B");`, poi dopo il blocco stampa `fuori`.',
   prog('struct Porta {\n    std::string nome;\n    Porta(std::string n) : nome(n) {\n        std::cout << "apro " << nome << \'\\n\';\n    }\n    ~Porta() {\n        std::cout << "chiudo " << nome << \'\\n\';\n    }\n};', '{\n    Porta a("A");\n    Porta b("B");\n}\nstd::cout << "fuori\\n";', ('iostream', 'string')),
   'apro A\napro B\nchiudo B\nchiudo A\nfuori',
   ['Il distruttore si scrive `~Porta() { ... }`.', 'Si chiude prima B, poi A: l\'ordine è inverso.']),
], B('Boss: lo zoo polimorfico', 'Nello zoo ogni animale fa a modo suo.', [
   ('Crea la classe astratta `Animale` (`nome` protetto, costruttore, `virtual std::string verso() const = 0`, `std::string presentati() const` che restituisce `"NOME fa VERSO"`, distruttore virtuale) e le figlie `Gatto` (`"miao"`) e `Cane` (`"bau"`).', 'Gatto g("Micio");\neq("gatto", g.presentati(), std::string("Micio fa miao"));\nconst Animale &a = Cane("Fido");\neq("cane", a.verso(), std::string("bau"));', ['`protected:` rende `nome` visibile alle figlie.', '`presentati` chiama `verso()`: funziona grazie a `virtual`.']),
   ('Scrivi `std::vector<std::unique_ptr<Animale>> zoo(const std::vector<std::string> &tipi)`: per ogni `"gatto"` o `"cane"` crea l\'animale (nome `"Animale N"`, N da 1), ignorando i tipi sconosciuti.', 'auto z = zoo({"gatto", "pesce", "cane"});\neq("quanti", z.size(), size_t(2));\nif (z.size() == 2) eq("secondo", z[1]->presentati(), std::string("Animale 2 fa bau"));', ['Un contatore per i nomi.', '`std::make_unique<Gatto>("Animale " + std::to_string(n))`']),
   ('Scrivi `int quanti_fanno(const std::vector<std::unique_ptr<Animale>> &z, const std::string &verso)`.', 'auto z = zoo({"gatto", "cane", "gatto"});\neq("miao", quanti_fanno(z, "miao"), 2);\neq("muu", quanti_fanno(z, "muu"), 0);', ['Scorri con `const auto &a`.', 'Confronta `a->verso() == verso`.']),
 ], prog('class Animale {\nprotected:\n    std::string nome;\n\npublic:\n    Animale(std::string n) : nome(n) {}\n    virtual std::string verso() const = 0;\n    std::string presentati() const { return nome + " fa " + verso(); }\n    virtual ~Animale() = default;\n};\n\nclass Gatto : public Animale {\npublic:\n    Gatto(std::string n) : Animale(n) {}\n    std::string verso() const override { return "miao"; }\n};\n\nclass Cane : public Animale {\npublic:\n    Cane(std::string n) : Animale(n) {}\n    std::string verso() const override { return "bau"; }\n};\n\nstd::vector<std::unique_ptr<Animale>> zoo(const std::vector<std::string> &tipi) {\n    std::vector<std::unique_ptr<Animale>> z;\n    int n = 1;\n    for (const auto &t : tipi) {\n        std::string nome = "Animale " + std::to_string(n);\n        if (t == "gatto") z.push_back(std::make_unique<Gatto>(nome));\n        else if (t == "cane") z.push_back(std::make_unique<Cane>(nome));\n        else continue;\n        n++;\n    }\n    return z;\n}\n\nint quanti_fanno(const std::vector<std::unique_ptr<Animale>> &z, const std::string &verso) {\n    int c = 0;\n    for (const auto &a : z) if (a->verso() == verso) c++;\n    return c;\n}', 'std::cout << Gatto("Micio").presentati() << \'\\n\';', ('iostream', 'memory', 'string', 'vector')),
   prog('// scrivi qui le classi e le funzioni', 'std::cout << "zoo\\n";', ('iostream', 'memory', 'string', 'vector'))))

# ------------------------------------------------------------ 10
sec('Template e C++ moderno', 'template di funzione e di classe, concept, variant, constexpr', [
 L('01-template', 'Template di funzione',
   """Un **template** è una funzione "con il tipo come parametro": il compilatore ne crea una versione per ogni tipo usato.

```cpp
template <typename T>
T massimo(T a, T b) {
    return a > b ? a : b;
}
massimo(3, 9);            // int
massimo(2.5, 1.0);        // double
massimo<std::string>("a", "b");
```""",
   'template <typename T>\nT primo(const std::vector<T> &v) { return v[0]; }',
   'Scrivi `template <typename T> int conta(const std::vector<T> &v, const T &x)` e `template <typename T> std::vector<T> ripeti(const T &x, int n)`.',
   prog('template <typename T>\nint conta(const std::vector<T> &v, const T &x) {\n    int c = 0;\n    for (const T &e : v) if (e == x) c++;\n    return c;\n}\n\ntemplate <typename T>\nstd::vector<T> ripeti(const T &x, int n) {\n    return std::vector<T>(n, x);\n}', 'std::cout << conta(std::vector<int>{1, 2, 1}, 1) << \'\\n\';', ('iostream', 'string', 'vector')),
   f'eq("int", conta({VI}{{1, 2, 1, 1}}, 1), 3);\neq("string", conta({VS}{{"a", "b"}}, std::string("c")), 0);\neq("ripeti", ripeti(std::string("ah"), 3), {VS}{{"ah", "ah", "ah"}});\neq("ripeti int", ripeti(7, 2), {VI}{{7, 7}});',
   ['`template <typename T>` prima della funzione.', '`std::vector<T>(n, x)` crea n copie di x.'], start=prog('// scrivi qui i template conta e ripeti', 'std::cout << "template\\n";', ('iostream', 'string', 'vector'))),
 L('02-classi-template', 'Template di classe',
   """Anche le classi possono essere template: `std::vector<T>` stesso lo è!

```cpp
template <typename T>
class Scatola {
    T contenuto;
public:
    Scatola(T c) : contenuto(c) {}
    T apri() const { return contenuto; }
};
Scatola<int> s(42);
```""",
   'template <typename T>\nstruct Coppia {\n    T a, b;\n    T somma() const { return a + b; }\n};',
   'Scrivi il template di classe `Pila<T>` con `void metti(const T &x)`, `T togli()` (toglie e restituisce l\'ultimo messo), `bool vuota() const` e `int quanti() const`, usando un `std::vector<T>` privato.',
   prog('template <typename T>\nclass Pila {\n    std::vector<T> dati;\n\npublic:\n    void metti(const T &x) { dati.push_back(x); }\n\n    T togli() {\n        T x = dati.back();\n        dati.pop_back();\n        return x;\n    }\n\n    bool vuota() const { return dati.empty(); }\n    int quanti() const { return dati.size(); }\n};', 'Pila<int> p;\np.metti(1);\nstd::cout << p.quanti() << \'\\n\';', ('iostream', 'string', 'vector')),
   'Pila<int> p;\np.metti(1);\np.metti(2);\np.metti(3);\neq("quanti", p.quanti(), 3);\neq("ultimo", p.togli(), 3);\neq("poi", p.togli(), 2);\neq("non vuota", p.vuota(), false);\nPila<std::string> s;\ns.metti("a");\neq("string", s.togli(), std::string("a"));\neq("vuota", s.vuota(), true);',
   ['`template <typename T> class Pila { std::vector<T> dati; public: ... };`', 'In `togli` salva `dati.back()` prima di `pop_back()`.'], start=prog('// scrivi qui il template Pila', 'std::cout << "pile\\n";', ('iostream', 'string', 'vector'))),
 L('03-concept', 'Vincoli sui tipi: concept',
   """Un **concept** (C++20) dice che cosa deve saper fare un tipo per usare un template. Se il tipo non va bene, l'errore è chiaro. Molti sono già pronti in `<concepts>`:

```cpp
template <std::integral T>      // solo interi
bool pari(T x) { return x % 2 == 0; }

template <typename T>
concept Misurabile = requires(T x) { x.size(); };   // un concept fatto da te
```""",
   'template <std::floating_point T>\nT meta(T x) { return x / 2; }',
   'Scrivi `template <std::integral T> T somma_cifre(T n)` (n ≥ 0) e il concept `Misurabile` (ha `.size()`) con `template <Misurabile T> bool vuoto(const T &x)`.',
   prog('template <std::integral T>\nT somma_cifre(T n) {\n    T s = 0;\n    while (n > 0) {\n        s += n % 10;\n        n /= 10;\n    }\n    return s;\n}\n\ntemplate <typename T>\nconcept Misurabile = requires(T x) { x.size(); };\n\ntemplate <Misurabile T>\nbool vuoto(const T &x) {\n    return x.size() == 0;\n}', 'std::cout << somma_cifre(2024) << \'\\n\';', ('concepts', 'iostream', 'string', 'vector')),
   'eq("int", somma_cifre(2024), 8);\neq("long long", somma_cifre(999999999999LL), 108LL);\neq("string vuota", vuoto(std::string("")), true);\neq("vector pieno", vuoto(std::vector<int>{1}), false);\ncheck("concept", Misurabile<std::string> && !Misurabile<int>, "string è Misurabile, int no");',
   ['`template <std::integral T>` al posto di `template <typename T>`.', '`concept Misurabile = requires(T x) { x.size(); };`'], start=prog('// scrivi qui somma_cifre, il concept Misurabile e vuoto', 'std::cout << "concept\\n";', ('concepts', 'iostream', 'string', 'vector'))),
 L('04-variant', 'Uno tra più tipi: variant',
   """Uno `std::variant<A, B>` (da `<variant>`) contiene **uno** tra più tipi. `std::holds_alternative<T>(v)` dice quale c'è, `std::get<T>(v)` lo estrae:

```cpp
std::variant<int, std::string> v = 42;
v = std::string("ciao");
if (std::holds_alternative<std::string>(v)) {
    std::cout << std::get<std::string>(v);
}
```""",
   'std::variant<int, double> n = 2.5;\nstd::cout << std::holds_alternative<double>(n) << \'\\n\';',
   'Scrivi `int peso(const std::variant<int, std::string, bool> &v)`: per un `int` il valore, per una stringa la lunghezza, per un `bool` 1 o 0.',
   prog('int peso(const std::variant<int, std::string, bool> &v) {\n    if (std::holds_alternative<int>(v)) return std::get<int>(v);\n    if (std::holds_alternative<std::string>(v)) return std::get<std::string>(v).size();\n    return std::get<bool>(v) ? 1 : 0;\n}', 'std::cout << peso(std::string("ciao")) << \'\\n\';', ('iostream', 'string', 'variant')),
   'eq("int", peso(7), 7);\neq("string", peso(std::string("ciao")), 4);\neq("vero", peso(true), 1);\neq("falso", peso(false), 0);',
   ['Controlla con `std::holds_alternative<int>(v)`.', 'Estrai con `std::get<int>(v)`.'], start=stub([('int peso(const std::variant<int, std::string, bool> &v)', '-1')], 'std::cout << peso(std::string("ciao")) << \'\\n\';', ('iostream', 'string', 'variant'))),
 L('05-constexpr', 'Calcoli al momento della compilazione',
   """Una funzione `constexpr` può essere calcolata **mentre si compila**, se gli argomenti sono noti. `static_assert` verifica una condizione durante la compilazione: se è falsa, il programma non compila nemmeno!

```cpp
constexpr int quadrato(int x) { return x * x; }
static_assert(quadrato(4) == 16);
constexpr int tabella = quadrato(12);   // calcolato dal compilatore
```""",
   'constexpr int cubo(int x) { return x * x * x; }\nstatic_assert(cubo(3) == 27);',
   'Scrivi `constexpr long long fattoriale(int n)` e `constexpr bool primo(int n)`, poi aggiungi nel tuo codice `static_assert(fattoriale(5) == 120);` e `static_assert(primo(97));`.',
   prog('constexpr long long fattoriale(int n) {\n    long long r = 1;\n    for (int i = 2; i <= n; i++) r *= i;\n    return r;\n}\n\nconstexpr bool primo(int n) {\n    if (n < 2) return false;\n    for (int d = 2; d * d <= n; d++) {\n        if (n % d == 0) return false;\n    }\n    return true;\n}\n\nstatic_assert(fattoriale(5) == 120);\nstatic_assert(primo(97));', 'std::cout << fattoriale(10) << \'\\n\';'),
   'constexpr long long f = fattoriale(15);\neq("15!", f, 1307674368000LL);\nconstexpr bool p = primo(91);\neq("91", p, false);\neq("2", primo(2), true);',
   ['Una funzione `constexpr` può avere cicli e variabili.', '`static_assert` va fuori dalle funzioni.'], start=prog('// scrivi qui fattoriale, primo e gli static_assert', 'std::cout << "compilatore al lavoro\\n";')),
], B('Boss: il Re dei template', 'L\'ultimo boss di C++ è generico in tutto.', [
   ('Scrivi `template <typename T> std::optional<T> massimo(const std::vector<T> &v)` (vuoto → `nullopt`).', 'eq("int", massimo(std::vector<int>{3, 9, 2}).value_or(-1), 9);\neq("string", massimo(std::vector<std::string>{"b", "c", "a"}).value_or(""), std::string("c"));\ncheck("vuoto", !massimo(std::vector<int>{}).has_value(), "con un vettore vuoto serve nullopt");', ['Se `v.empty()` restituisci `std::nullopt`.', 'Altrimenti un ciclo che tiene il più grande.']),
   ('Scrivi il template di classe `Inventario<T>` con `void aggiungi(const T &x, int n = 1)`, `int quanti(const T &x) const` e `int totale() const`, usando una `std::map<T, int>` privata.', 'Inventario<std::string> i;\ni.aggiungi("pozione", 3);\ni.aggiungi("spada");\ni.aggiungi("pozione");\neq("pozioni", i.quanti("pozione"), 4);\neq("assente", i.quanti("arco"), 0);\neq("totale", i.totale(), 5);', ['In `quanti` (che è `const`) usa `find` sulla map.', '`totale` somma tutti i valori.']),
   ('Scrivi `template <typename T, typename F> auto trasforma(const std::vector<T> &v, F f)`: un vector con f applicata a ogni elemento (il tipo del risultato lo deduce il compilatore: `std::vector<decltype(f(v[0]))>`).', 'auto l = trasforma(std::vector<std::string>{"re", "drago"}, [](const std::string &s) { return (int)s.size(); });\neq("lunghezze", l, std::vector<int>{2, 5});\nauto d = trasforma(std::vector<int>{1, 2}, [](int x) { return x * 0.5; });\neq("metà", d, std::vector<double>{0.5, 1.0});', ['`std::vector<decltype(f(v[0]))> r;`', '`for (const auto &x : v) r.push_back(f(x));`']),
 ], prog('template <typename T>\nstd::optional<T> massimo(const std::vector<T> &v) {\n    if (v.empty()) return std::nullopt;\n    T m = v[0];\n    for (const T &x : v) if (x > m) m = x;\n    return m;\n}\n\ntemplate <typename T>\nclass Inventario {\n    std::map<T, int> conti;\n\npublic:\n    void aggiungi(const T &x, int n = 1) { conti[x] += n; }\n\n    int quanti(const T &x) const {\n        auto it = conti.find(x);\n        return it == conti.end() ? 0 : it->second;\n    }\n\n    int totale() const {\n        int t = 0;\n        for (const auto &[k, n] : conti) t += n;\n        return t;\n    }\n};\n\ntemplate <typename T, typename F>\nauto trasforma(const std::vector<T> &v, F f) {\n    std::vector<decltype(f(v[0]))> r;\n    for (const auto &x : v) r.push_back(f(x));\n    return r;\n}', 'std::cout << massimo(std::vector<int>{3, 9}).value_or(0) << \'\\n\';', ('iostream', 'map', 'optional', 'string', 'vector')),
   prog('// scrivi qui i template', 'std::cout << "il re attende\\n";', ('iostream', 'map', 'optional', 'string', 'vector'))))
