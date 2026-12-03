# Corso di C: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'c'
S = []


def prog(body='', main='', incs=('stdio.h',)):
    """Un programma completo: include, corpo e main."""
    inc = ''.join(f'#include <{i}>\n' for i in incs)
    m = ''.join('    ' + l + '\n' if l else '\n' for l in main.split('\n')) if main else ''
    b = body.strip('\n') + '\n\n' if body else ''
    return f'{inc}\n{b}int main(void) {{\n{m}    return 0;\n}}\n'


COMMENT = prog(main='// scrivi qui').rstrip('\n')


def stub(sigs, main, incs=('stdio.h',), extra=''):
    """Codice iniziale: funzioni vuote (firma, valore restituito) da completare."""
    body = '\n\n'.join(f'{s} {{\n    // scrivi qui\n' + (f'    return {z};\n' if z else '') + '}' for s, z in sigs)
    return prog((extra.strip('\n') + '\n\n' if extra else '') + body, main, incs)


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def O(id, title, expl, ex, task, sol, out, hints, **kw):
    """Livello verificato confrontando l'output."""
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=None, out=out, hints=hints, **kw)


def P(id, title, expl, ex, code, hints):
    return dict(id=id, title=title, type='predict', expl=expl, ex=ex, code=code, hints=hints)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol, start):
    return dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol, start=start)


# ------------------------------------------------------------ 1
sec('Primi passi', 'printf, variabili, divisione intera, double e cast, costanti', [
 O('01-printf', 'Il primo programma',
   """Un programma C parte dalla funzione `main`. Per stampare si usa `printf`, che sta nella libreria `stdio.h`. A capo **non** si va da soli: serve `\\n`.

```c
#include <stdio.h>

int main(void) {
    printf("Ciao!\\n");
    return 0;
}
```

Ogni istruzione finisce con `;`. `return 0` dice "tutto bene".""",
   'printf("Benvenuto in PixelCode\\n");',
   'Stampa due righe: `Ciao, mondo!` e poi `Compilato!`',
   prog(main='printf("Ciao, mondo!\\n");\nprintf("Compilato!\\n");'),
   'Ciao, mondo!\nCompilato!',
   ['Due `printf`, ognuno con `\\n` alla fine.', 'Attenzione a maiuscole e punteggiatura.']),
 O('02-variabili', 'Variabili e %d',
   """Una variabile ha un **tipo** che va dichiarato: `int` è un intero. Per stamparla, `printf` usa un **segnaposto**: `%d` per gli interi.

```c
int vite = 3;
vite = vite - 1;
vite += 5;
printf("Vite: %d\\n", vite);
```""",
   'int oro = 50;\noro += 10;\nprintf("Oro: %d\\n", oro);',
   'Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.',
   prog(main='int monete = 20;\nmonete += 15;\nmonete *= 2;\nprintf("Monete: %d\\n", monete);'),
   'Monete: 70',
   ['`int monete = 20;` poi `monete += 15;` e `monete *= 2;`', '`printf("Monete: %d\\n", monete);`']),
 L('03-divisione', 'Divisione intera e resto',
   """Tra due `int`, `/` fa la divisione **intera** (`7 / 2` è `3`) e `%` dà il **resto** (`7 % 2` è `1`).

Una **funzione** riceve dei parametri e con `return` restituisce un valore del tipo indicato prima del nome:

```c
int ore(int minuti) {
    return minuti / 60;
}
```""",
   'printf("%d %d\\n", 17 / 5, 17 % 5);',
   'Completa `int minuti_avanzati(int totale)`: i minuti che avanzano dopo aver tolto le ore piene.',
   prog('int minuti_avanzati(int totale) {\n    return totale % 60;\n}', 'printf("%d\\n", minuti_avanzati(135));'),
   'eq_int("135", minuti_avanzati(135), 15);\neq_int("60", minuti_avanzati(60), 0);\neq_int("59", minuti_avanzati(59), 59);',
   ['Un\'ora ha 60 minuti.', '`return totale % 60;`'], start=stub([('int minuti_avanzati(int totale)', '-1')], 'printf("%d\\n", minuti_avanzati(135));')),
 L('04-double', 'Numeri con la virgola e cast',
   """`double` contiene numeri con la virgola e si stampa con `%f` (o `%.2f` per 2 decimali). Per dividere due interi **con** la virgola, uno dei due va **convertito** (*cast*):

```c
int a = 7, b = 2;
double m = (double)a / b;   // 3.5
printf("%.1f\\n", m);
```""",
   'double prezzo = 3.5;\nprintf("%.2f\\n", prezzo * 3);',
   'Completa `double media(int a, int b)`: la media con la virgola.',
   prog('double media(int a, int b) {\n    return (a + b) / 2.0;\n}', 'printf("%.1f\\n", media(3, 4));'),
   'eq_double("3 e 4", media(3, 4), 3.5);\neq_double("2 e 4", media(2, 4), 3.0);',
   ['Dividi per `2.0` oppure fai il cast: `(double)(a + b) / 2`.', 'Senza, `7 / 2` darebbe 3.'], start=stub([('double media(int a, int b)', '0')], 'printf("%.1f\\n", media(3, 4));')),
 L('05-costanti', 'Costanti: #define e const',
   """Valori che non cambiano si dichiarano come costanti:

```c
#define VITA_MAX 100        // sostituito prima di compilare
const double PI = 3.14159;  // variabile in sola lettura
```""",
   '#define GIORNI 7\nprintf("%d\\n", GIORNI * 4);',
   'Definisci `SECONDI_ORA` (3600) con `#define` e completa `int secondi(int ore, int minuti)`.',
   prog('#define SECONDI_ORA 3600\n\nint secondi(int ore, int minuti) {\n    return ore * SECONDI_ORA + minuti * 60;\n}', 'printf("%d\\n", secondi(1, 30));'),
   'eq_int("costante", SECONDI_ORA, 3600);\neq_int("1h30", secondi(1, 30), 5400);\neq_int("0h1", secondi(0, 1), 60);',
   ['`#define SECONDI_ORA 3600` (senza `=` e senza `;`).', 'Un minuto sono 60 secondi.'], start=stub([('int secondi(int ore, int minuti)', '0')], 'printf("%d\\n", secondi(1, 30));')),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera, `%d` stampa interi, `%.1f` un decimale, e senza `\\n` si resta sulla stessa riga.',
   'printf("a");\nprintf("b\\n");',
   prog(main='int x = 7, y = 2;\nprintf("%d\\n", x / y);\nprintf("%d\\n", x % y);\nprintf("%.1f\\n", (double)x / y);\nprintf("%d", x);\nprintf("%d\\n", y);\nprintf("%d-%d\\n", y * 10, x + y);'),
   ['`(double)7 / 2` è 3.5.', 'Il quarto `printf` non va a capo.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Scrivi `int totale(int prezzo, int quantita)`.', 'eq_int("totale", totale(12, 5), 60);', ['`return prezzo * quantita;`', 'Il tipo restituito è `int`.']),
   ('Scrivi `int monete20(int resto)` (quante monete da 20) e `int avanzo(int resto)`.', 'eq_int("monete 40", monete20(40), 2);\neq_int("avanzo 40", avanzo(40), 0);\neq_int("monete 47", monete20(47), 2);\neq_int("avanzo 47", avanzo(47), 7);', ['Divisione intera per 20.', 'Il resto con `%`.']),
   ('Scrivi `double prezzo_scontato(int prezzo, int sconto)` (sconto in percentuale).', 'eq_double("20%", prezzo_scontato(50, 20), 40.0);\neq_double("15%", prezzo_scontato(10, 15), 8.5);', ['`prezzo * (100 - sconto) / 100.0`', 'Usa `100.0` per avere la virgola.']),
 ], prog('int totale(int prezzo, int quantita) {\n    return prezzo * quantita;\n}\n\nint monete20(int resto) {\n    return resto / 20;\n}\n\nint avanzo(int resto) {\n    return resto % 20;\n}\n\ndouble prezzo_scontato(int prezzo, int sconto) {\n    return prezzo * (100 - sconto) / 100.0;\n}', 'printf("%d\\n", totale(12, 5));'),
   prog('// scrivi qui le funzioni', 'printf("negozio aperto\\n");')))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'confronti, if, else if, && || !, operatore ternario, switch', [
 L('01-confronti', 'Vero e falso in C',
   """In C un confronto (`==`, `!=`, `<`, `>`, `<=`, `>=`) vale `1` se è vero e `0` se è falso. Qualsiasi numero diverso da 0 conta come "vero". (Con `#include <stdbool.h>` esistono anche `bool`, `true` e `false`.)

```c
printf("%d\\n", 5 > 3);   // 1
printf("%d\\n", 2 == 3);  // 0
```""",
   'int vite = 0;\nprintf("%d\\n", vite == 0);',
   'Completa `int sconfitto(int vite)`: 1 se le vite sono 0 o meno, altrimenti 0.',
   prog('int sconfitto(int vite) {\n    return vite <= 0;\n}', 'printf("%d\\n", sconfitto(0));'),
   'eq_int("0 vite", sconfitto(0), 1);\neq_int("3 vite", sconfitto(3), 0);\neq_int("-1", sconfitto(-1), 1);',
   ['`return vite <= 0;`', 'Il confronto vale già 1 o 0.'], start=stub([('int sconfitto(int vite)', '-1')], 'printf("%d\\n", sconfitto(0));')),
 L('02-if', 'Se... altrimenti: if ed else',
   """La condizione dell'`if` va tra parentesi; il blocco tra graffe:

```c
if (punti >= 100) {
    printf("Superato!\\n");
} else {
    printf("Riprova\\n");
}
```""",
   'int eta = 15;\nif (eta >= 18) {\n    printf("maggiorenne\\n");\n} else {\n    printf("minorenne\\n");\n}',
   'Completa `int valore_assoluto(int n)` con un `if`.',
   prog('int valore_assoluto(int n) {\n    if (n < 0) {\n        return -n;\n    } else {\n        return n;\n    }\n}', 'printf("%d\\n", valore_assoluto(-5));'),
   'eq_int("-5", valore_assoluto(-5), 5);\neq_int("7", valore_assoluto(7), 7);\neq_int("0", valore_assoluto(0), 0);',
   ['Se `n < 0` restituisci `-n`.', 'Altrimenti `n`.'], start=stub([('int valore_assoluto(int n)', '-1')], 'printf("%d\\n", valore_assoluto(-5));')),
 L('03-else-if', 'Più casi: else if',
   """`else if` aggiunge altri casi, controllati in ordine. Una funzione può anche restituire un testo: il tipo è `const char *` (lo capirai bene con i puntatori).

```c
const char *giudizio(int voto) {
    if (voto >= 9) return "ottimo";
    else if (voto >= 6) return "sufficiente";
    return "insufficiente";
}
```""",
   'int t = 18;\nif (t > 25) printf("caldo\\n");\nelse if (t > 15) printf("mite\\n");\nelse printf("freddo\\n");',
   'Completa `const char *rango(int punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   prog('const char *rango(int punti) {\n    if (punti >= 90) return "oro";\n    else if (punti >= 70) return "argento";\n    else if (punti >= 50) return "bronzo";\n    return "nessuno";\n}', 'printf("%s\\n", rango(75));'),
   'eq_str("95", rango(95), "oro");\neq_str("70", rango(70), "argento");\neq_str("55", rango(55), "bronzo");\neq_str("10", rango(10), "nessuno");',
   ['Parti dalla soglia più alta.', 'Con una sola istruzione le graffe si possono omettere.'], start=stub([('const char *rango(int punti)', '""')], 'printf("%s\\n", rango(75));')),
 L('04-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non):

```c
if (eta >= 12 && biglietto) { ... }
if (!piove) { ... }
```""",
   'int pioggia = 0;\nprintf("%d %d\\n", !pioggia, 1 && pioggia);',
   'Completa `int puo_entrare(int eta, int biglietto)`: 1 se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   prog('int puo_entrare(int eta, int biglietto) {\n    return (eta >= 12 && biglietto) || eta >= 65;\n}', 'printf("%d\\n", puo_entrare(14, 1));'),
   'eq_int("ragazzo con biglietto", puo_entrare(14, 1), 1);\neq_int("ragazzo senza", puo_entrare(14, 0), 0);\neq_int("bambino", puo_entrare(8, 1), 0);\neq_int("anziano", puo_entrare(70, 0), 1);',
   ['Due casi uniti da `||`.', 'Il risultato dei confronti è già 1 o 0.'], start=stub([('int puo_entrare(int eta, int biglietto)', '-1')], 'printf("%d\\n", puo_entrare(14, 1));')),
 L('05-ternario', 'L\'operatore ternario',
   """`condizione ? a : b` vale `a` se la condizione è vera, altrimenti `b`. È un `if` dentro un'espressione:

```c
int max = (a > b) ? a : b;
printf("%s\\n", n % 2 == 0 ? "pari" : "dispari");
```""",
   'int n = 7;\nprintf("%s\\n", n % 2 == 0 ? "pari" : "dispari");',
   'Completa `int massimo3(int a, int b, int c)` usando l\'operatore ternario (anche due volte).',
   prog('int massimo3(int a, int b, int c) {\n    int m = a > b ? a : b;\n    return m > c ? m : c;\n}', 'printf("%d\\n", massimo3(3, 9, 4));'),
   'eq_int("in mezzo", massimo3(3, 9, 4), 9);\neq_int("ultimo", massimo3(1, 2, 3), 3);\neq_int("primo", massimo3(5, 5, -1), 5);',
   ['Prima il massimo tra `a` e `b`.', 'Poi confrontalo con `c`.'], start=stub([('int massimo3(int a, int b, int c)', '0')], 'printf("%d\\n", massimo3(3, 9, 4));')),
 L('06-switch', 'Scegliere tra tanti: switch',
   """`switch` confronta un intero (o un carattere) con dei casi. Attenzione: senza `break` si "cade" nel caso successivo!

```c
switch (giorno) {
    case 6:
    case 7:
        printf("weekend\\n");
        break;
    default:
        printf("feriale\\n");
}
```""",
   "char c = 'b';\nswitch (c) {\n    case 'a': printf(\"A\\n\"); break;\n    case 'b': printf(\"B\\n\"); break;\n    default: printf(\"?\\n\");\n}",
   'Completa `int giorni_mese(int mese)` (anno non bisestile) con uno `switch`: 2 → 28; 4, 6, 9, 11 → 30; da 1 a 12 gli altri → 31; altrimenti 0.',
   prog('int giorni_mese(int mese) {\n    switch (mese) {\n        case 2:\n            return 28;\n        case 4: case 6: case 9: case 11:\n            return 30;\n        case 1: case 3: case 5: case 7: case 8: case 10: case 12:\n            return 31;\n        default:\n            return 0;\n    }\n}', 'printf("%d\\n", giorni_mese(4));'),
   'eq_int("febbraio", giorni_mese(2), 28);\neq_int("aprile", giorni_mese(4), 30);\neq_int("gennaio", giorni_mese(1), 31);\neq_int("dicembre", giorni_mese(12), 31);\neq_int("13", giorni_mese(13), 0);',
   ['Più `case` di fila condividono lo stesso codice.', 'Con `return` non serve il `break`.'], start=stub([('int giorni_mese(int mese)', '-1')], 'printf("%d\\n", giorni_mese(4));')),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `int pedaggio(int eta)`: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq_int("bambino", pedaggio(6), 0);\neq_int("adulto", pedaggio(30), 5);\neq_int("10 anni", pedaggio(10), 5);\neq_int("anziano", pedaggio(70), 2);', ['Una catena di `if` / `else if`.', 'Attenzione ai confini: 10 paga.']),
   ('Scrivi `int puo_passare(int eta, int monete)`: 1 se le monete bastano.', 'eq_int("bastano", puo_passare(30, 5), 1);\neq_int("non bastano", puo_passare(30, 4), 0);', ['`return monete >= pedaggio(eta);`', 'Riusa `pedaggio`.']),
   ('Scrivi `int mancanti(int eta, int monete)`: quante monete mancano (0 se bastano), con l\'operatore ternario.', 'eq_int("passa", mancanti(30, 9), 0);\neq_int("mancano", mancanti(30, 2), 3);', ['`int m = pedaggio(eta) - monete;`', '`return m > 0 ? m : 0;`']),
 ], prog('int pedaggio(int eta) {\n    if (eta < 10) return 0;\n    else if (eta >= 65) return 2;\n    return 5;\n}\n\nint puo_passare(int eta, int monete) {\n    return monete >= pedaggio(eta);\n}\n\nint mancanti(int eta, int monete) {\n    int m = pedaggio(eta) - monete;\n    return m > 0 ? m : 0;\n}', 'printf("%d\\n", mancanti(30, 2));'),
   prog('// scrivi qui le funzioni', 'printf("il ponte\\n");')))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for, accumulatori, while, do-while, break e continue, cicli annidati', [
 O('01-for', 'Il ciclo for',
   """Il `for` ha tre parti: inizio; condizione; passo.

```c
for (int i = 0; i < 3; i++) {
    printf("giro %d\\n", i);
}
```

`i++` aumenta di 1.""",
   'for (int i = 1; i <= 3; i++) {\n    printf("%d\\n", i * 10);\n}',
   'Stampa i numeri da 1 a 5, uno per riga.',
   prog(main='for (int i = 1; i <= 5; i++) {\n    printf("%d\\n", i);\n}'),
   '1\n2\n3\n4\n5',
   ['`for (int i = 1; i <= 5; i++)`', 'Nel ciclo `printf("%d\\n", i);`']),
 L('02-accumulatore', 'Accumulare un risultato',
   """Un **accumulatore** parte da un valore iniziale e si aggiorna a ogni giro:

```c
int totale = 0;
for (int i = 1; i <= 3; i++) {
    totale += i;
}
```""",
   'int prodotto = 1;\nfor (int i = 1; i <= 4; i++) prodotto *= i;\nprintf("%d\\n", prodotto);',
   'Completa `int somma_pari(int n)`: la somma dei pari da 2 a n (passo `i += 2`).',
   prog('int somma_pari(int n) {\n    int totale = 0;\n    for (int i = 2; i <= n; i += 2) {\n        totale += i;\n    }\n    return totale;\n}', 'printf("%d\\n", somma_pari(10));'),
   'eq_int("fino a 10", somma_pari(10), 30);\neq_int("fino a 7", somma_pari(7), 12);\neq_int("fino a 1", somma_pari(1), 0);',
   ['Parti da `int totale = 0;` e da `i = 2`.', 'Il passo è `i += 2`.'], start=stub([('int somma_pari(int n)', '-1')], 'printf("%d\\n", somma_pari(10));')),
 L('03-while', 'Finché è vero: while',
   """`while (condizione)` ripete finché la condizione è vera:

```c
int n = 1;
while (n < 100) {
    n *= 2;
}
```""",
   'int vite = 3;\nwhile (vite > 0) {\n    printf("vite: %d\\n", vite);\n    vite--;\n}',
   'Completa `int cifre(int n)`: quante cifre ha un numero positivo (dividi per 10 finché arrivi a 0). Per 0 la risposta è 1.',
   prog('int cifre(int n) {\n    int c = 0;\n    while (n > 0) {\n        n /= 10;\n        c++;\n    }\n    return c > 0 ? c : 1;\n}', 'printf("%d\\n", cifre(2024));'),
   'eq_int("2024", cifre(2024), 4);\neq_int("7", cifre(7), 1);\neq_int("0", cifre(0), 1);\neq_int("100000", cifre(100000), 6);',
   ['`while (n > 0) { n /= 10; c++; }`', 'Attenzione al caso 0.'], start=stub([('int cifre(int n)', '0')], 'printf("%d\\n", cifre(2024));')),
 L('04-do-while', 'Almeno una volta: do-while',
   """`do { ... } while (condizione);` esegue il blocco **almeno una volta**, poi controlla la condizione:

```c
int n = 0;
do {
    printf("%d\\n", n);
    n++;
} while (n < 3);
```""",
   'int x = 10;\ndo {\n    printf("eseguito con x = %d\\n", x);\n} while (x < 5);',
   'Completa `int somma_cifre(int n)` con un `do-while`: la somma delle cifre (`n % 10` è l\'ultima cifra). Per 0 dà 0.',
   prog('int somma_cifre(int n) {\n    int s = 0;\n    do {\n        s += n % 10;\n        n /= 10;\n    } while (n > 0);\n    return s;\n}', 'printf("%d\\n", somma_cifre(2024));'),
   'eq_int("2024", somma_cifre(2024), 8);\neq_int("999", somma_cifre(999), 27);\neq_int("0", somma_cifre(0), 0);',
   ['`s += n % 10;` poi `n /= 10;`', 'La condizione: `while (n > 0);` con il punto e virgola.'], start=stub([('int somma_cifre(int n)', '-1')], 'printf("%d\\n", somma_cifre(2024));')),
 L('05-break-continue', 'break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro successivo

```c
for (int i = 1; i <= 10; i++) {
    if (i % 3 == 0) continue;   // salta i multipli di 3
    if (i > 7) break;           // basta così
    printf("%d\\n", i);
}
```""",
   'for (int i = 1; i <= 6; i++) {\n    if (i % 2 == 0) continue;\n    printf("%d ", i);\n}\nprintf("\\n");',
   'Completa `int primo_divisore(int n)`: il più piccolo divisore di n maggiore di 1 (per un numero primo è n stesso). Usa `break`.',
   prog('int primo_divisore(int n) {\n    int d;\n    for (d = 2; d < n; d++) {\n        if (n % d == 0) break;\n    }\n    return d;\n}', 'printf("%d\\n", primo_divisore(91));'),
   'eq_int("91", primo_divisore(91), 7);\neq_int("primo", primo_divisore(13), 13);\neq_int("pari", primo_divisore(100), 2);',
   ['Dichiara `d` **fuori** dal `for`, così esiste anche dopo.', 'Appena `n % d == 0`, `break`.'], start=stub([('int primo_divisore(int n)', '0')], 'printf("%d\\n", primo_divisore(91));')),
 O('06-annidati', 'Cicli annidati',
   """Per ogni giro del ciclo esterno, quello interno fa tutti i suoi giri:

```c
for (int r = 1; r <= 2; r++) {
    for (int c = 1; c <= 3; c++) {
        printf("%d ", r * c);
    }
    printf("\\n");
}
```""",
   'for (int i = 1; i <= 3; i++) {\n    for (int j = 0; j < i; j++) printf("*");\n    printf("\\n");\n}',
   'Stampa questa piramide rovesciata di 4 righe (con due cicli annidati):\n\n```\n****\n***\n**\n*\n```',
   prog(main='for (int r = 4; r >= 1; r--) {\n    for (int c = 0; c < r; c++) {\n        printf("*");\n    }\n    printf("\\n");\n}'),
   '****\n***\n**\n*',
   ['Il ciclo esterno scende da 4 a 1.', 'Quello interno stampa tanti `*` quanto vale la riga.']),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `long long fattoriale(int n)` (il fattoriale di 0 è 1; `long long` contiene interi molto grandi).', 'eq_int("5!", fattoriale(5), 120);\neq_int("0!", fattoriale(0), 1);\neq_int("15!", fattoriale(15), 1307674368000LL);', ['Accumulatore `long long r = 1;`', '`for (int i = 2; i <= n; i++) r *= i;`']),
   ('Scrivi `int scale(int piani)`: quante scale servono se ognuna sale 3 piani (usa un `while`).', 'eq_int("10 piani", scale(10), 4);\neq_int("9 piani", scale(9), 3);\neq_int("0", scale(0), 0);', ['Due variabili: piani saliti e scale.', '`while (saliti < piani)`']),
   ('Scrivi `int primo(int n)`: 1 se n è primo, 0 altrimenti (prova i divisori finché `d * d <= n`).', 'eq_int("2", primo(2), 1);\neq_int("97", primo(97), 1);\neq_int("91", primo(91), 0);\neq_int("1", primo(1), 0);', ['I numeri minori di 2 non sono primi.', 'Se trovi un divisore, `return 0;`']),
 ], prog('long long fattoriale(int n) {\n    long long r = 1;\n    for (int i = 2; i <= n; i++) r *= i;\n    return r;\n}\n\nint scale(int piani) {\n    int saliti = 0, n = 0;\n    while (saliti < piani) {\n        saliti += 3;\n        n++;\n    }\n    return n;\n}\n\nint primo(int n) {\n    if (n < 2) return 0;\n    for (int d = 2; d * d <= n; d++) {\n        if (n % d == 0) return 0;\n    }\n    return 1;\n}', 'printf("%lld\\n", fattoriale(5));'),
   prog('// scrivi qui le funzioni', 'printf("la torre\\n");')))

# ------------------------------------------------------------ 4
sec('Funzioni', 'funzioni, void, prototipi, ricorsione, variabili static', [
 L('01-funzioni', 'Definire una funzione',
   """Una funzione dichiara il tipo del risultato, il nome e i parametri con il loro tipo:

```c
int area(int base, int altezza) {
    return base * altezza;
}
```

I parametri sono **copie**: modificarli dentro la funzione non cambia le variabili di chi chiama.""",
   'int doppio(int n) {\n    return n * 2;\n}',
   'Scrivi `int perimetro(int base, int altezza)` per un rettangolo.',
   prog('int perimetro(int base, int altezza) {\n    return 2 * (base + altezza);\n}', 'printf("%d\\n", perimetro(3, 4));'),
   'eq_int("3x4", perimetro(3, 4), 14);\neq_int("1x1", perimetro(1, 1), 4);',
   ['`int perimetro(int base, int altezza) { ... }`', '`return 2 * (base + altezza);`'], start=prog('// scrivi qui la funzione perimetro', 'printf("rettangoli\\n");')),
 O('02-void', 'Funzioni void',
   """Una funzione che non restituisce niente ha tipo `void`: fa qualcosa (ad esempio stampa) e basta.

```c
void saluta(const char *nome) {
    printf("Ciao %s!\\n", nome);
}
```

`%s` è il segnaposto per il testo.""",
   'void linea(int n) {\n    for (int i = 0; i < n; i++) printf("-");\n    printf("\\n");\n}',
   'Scrivi `void cornice(int n)` che stampa una riga di n `#`, e in `main` chiamala con 3, 5 e 1.',
   prog('void cornice(int n) {\n    for (int i = 0; i < n; i++) {\n        printf("#");\n    }\n    printf("\\n");\n}', 'cornice(3);\ncornice(5);\ncornice(1);'),
   '###\n#####\n#',
   ['`void cornice(int n) { ... }` con un `for`.', 'Nel `main`: `cornice(3); cornice(5); cornice(1);`']),
 L('03-prototipi', 'Prototipi',
   """In C una funzione va **dichiarata prima** di essere usata. Se la scrivi dopo, metti in cima il suo **prototipo**: la firma seguita da `;`.

```c
int quadrato(int n);   // prototipo

int main(void) {
    printf("%d\\n", quadrato(4));
    return 0;
}

int quadrato(int n) {
    return n * n;
}
```""",
   'int triplo(int n);\n\nint triplo(int n) { return n * 3; }',
   'Nel codice `cubo` usa `quadrato`, che è scritta dopo. Aggiungi il **prototipo** di `quadrato` in cima e scrivi il corpo di entrambe.',
   '#include <stdio.h>\n\nint quadrato(int n);\n\nint cubo(int n) {\n    return quadrato(n) * n;\n}\n\nint quadrato(int n) {\n    return n * n;\n}\n\nint main(void) {\n    printf("%d\\n", cubo(3));\n    return 0;\n}\n',
   'eq_int("cubo 3", cubo(3), 27);\neq_int("quadrato 5", quadrato(5), 25);',
   ['Il prototipo: `int quadrato(int n);`', '`cubo` restituisce `quadrato(n) * n`.'],
   start='#include <stdio.h>\n\n// prototipo qui\n\nint cubo(int n) {\n    // usa quadrato\n    return 0;\n}\n\nint quadrato(int n) {\n    // scrivi qui\n    return 0;\n}\n\nint main(void) {\n    printf("%d\\n", cubo(3));\n    return 0;\n}\n'),
 L('04-ricorsione', 'Ricorsione',
   """Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un **caso base** che si risolve subito:

```c
int fattoriale(int n) {
    if (n <= 1) return 1;          // caso base
    return n * fattoriale(n - 1);  // passo ricorsivo
}
```""",
   'int somma(int n) {\n    if (n == 0) return 0;\n    return n + somma(n - 1);\n}',
   'Scrivi `int potenza(int b, int e)` in modo ricorsivo (b alla e, con e ≥ 0).',
   prog('int potenza(int b, int e) {\n    if (e == 0) return 1;\n    return b * potenza(b, e - 1);\n}', 'printf("%d\\n", potenza(2, 10));'),
   'eq_int("2^10", potenza(2, 10), 1024);\neq_int("3^0", potenza(3, 0), 1);\neq_int("5^3", potenza(5, 3), 125);',
   ['Caso base: `e == 0` → 1.', 'Passo: `b * potenza(b, e - 1)`.'], start=stub([('int potenza(int b, int e)', '0')], 'printf("%d\\n", potenza(2, 10));')),
 L('05-fibonacci', 'Ricorsione doppia',
   """Una funzione può chiamare sé stessa **più volte**. La successione di Fibonacci: ogni numero è la somma dei due precedenti (0, 1, 1, 2, 3, 5, 8…).

```c
fib(0) = 0, fib(1) = 1
fib(n) = fib(n - 1) + fib(n - 2)
```""",
   'int conta_giu(int n) {\n    if (n < 0) return 0;\n    printf("%d\\n", n);\n    return conta_giu(n - 1);\n}',
   'Scrivi `int fib(int n)` in modo ricorsivo.',
   prog('int fib(int n) {\n    if (n < 2) return n;\n    return fib(n - 1) + fib(n - 2);\n}', 'printf("%d\\n", fib(10));'),
   'eq_int("fib 0", fib(0), 0);\neq_int("fib 1", fib(1), 1);\neq_int("fib 10", fib(10), 55);\neq_int("fib 20", fib(20), 6765);',
   ['Due casi base: 0 e 1 (cioè `n < 2` → `n`).', '`return fib(n - 1) + fib(n - 2);`'], start=stub([('int fib(int n)', '-1')], 'printf("%d\\n", fib(10));')),
 L('06-static', 'Memoria tra le chiamate: static',
   """Una variabile locale normale "muore" alla fine della funzione. Se è `static`, invece, **conserva il valore** tra una chiamata e l'altra (e viene inizializzata una volta sola):

```c
int prossimo_id(void) {
    static int id = 0;
    id++;
    return id;
}
```""",
   'void chiamata(void) {\n    static int volte = 0;\n    volte++;\n    printf("chiamata %d\\n", volte);\n}',
   'Scrivi `int biglietto(void)` che restituisce 100 alla prima chiamata, poi 101, 102…',
   prog('int biglietto(void) {\n    static int n = 100;\n    return n++;\n}', 'printf("biglietteria aperta\\n");'),
   'int a = biglietto();\nint b = biglietto();\nint c = biglietto();\neq_int("primo", a, 100);\neq_int("secondo", b, 101);\neq_int("terzo", c, 102);',
   ['`static int n = 100;`', '`return n++;` restituisce n e poi lo aumenta.'], start=stub([('int biglietto(void)', '0')], 'printf("biglietteria aperta\\n");')),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni.', [
   ('Scrivi `double fahrenheit(double c)` (F = C × 9 / 5 + 32).', 'eq_double("0", fahrenheit(0), 32);\neq_double("37", fahrenheit(37), 98.6);', ['`return c * 9 / 5 + 32;`', 'Con `double` la divisione ha la virgola.']),
   ('Scrivi `int mcd(int a, int b)` ricorsiva (algoritmo di Euclide: se b è 0 il risultato è a, altrimenti `mcd(b, a % b)`).', 'eq_int("12 e 18", mcd(12, 18), 6);\neq_int("17 e 5", mcd(17, 5), 1);\neq_int("con 0", mcd(7, 0), 7);', ['Caso base: `b == 0`.', '`return mcd(b, a % b);`']),
   ('Scrivi `int contatore_pozioni(int aggiungi)`: tiene un totale `static` (parte da 0), ci somma `aggiungi` e lo restituisce.', 'int x = contatore_pozioni(3);\nint y = contatore_pozioni(4);\neq_int("prima", x, 3);\neq_int("dopo", y, 7);', ['`static int totale = 0;`', '`totale += aggiungi; return totale;`']),
 ], prog('double fahrenheit(double c) {\n    return c * 9 / 5 + 32;\n}\n\nint mcd(int a, int b) {\n    if (b == 0) return a;\n    return mcd(b, a % b);\n}\n\nint contatore_pozioni(int aggiungi) {\n    static int totale = 0;\n    totale += aggiungi;\n    return totale;\n}', 'printf("%d\\n", mcd(12, 18));'),
   prog('// scrivi qui le funzioni', 'printf("alchimia\\n");')))

# ------------------------------------------------------------ 5
sec('Array', 'dichiarare, scorrere, passare a funzioni, cercare, matrici, ordinare', [
 L('01-array', 'Array',
   """Un **array** è una fila di valori dello stesso tipo, con una lunghezza fissa. Gli indici partono da 0:

```c
int voti[4] = {7, 9, 6, 8};
voti[0]          // 7
voti[3] = 10;    // cambia l'ultimo
```

C **non controlla** gli indici: leggere `voti[4]` è un errore grave (fuori dall'array).""",
   'int n[3] = {4, 8, 15};\nprintf("%d\\n", n[1] + n[2]);',
   'Completa `int somma3(void)`: crea l\'array `int v[3] = {5, 10, 20};`, raddoppia il secondo elemento e restituisci la somma dei tre.',
   prog('int somma3(void) {\n    int v[3] = {5, 10, 20};\n    v[1] *= 2;\n    return v[0] + v[1] + v[2];\n}', 'printf("%d\\n", somma3());'),
   'eq_int("somma", somma3(), 45);',
   ['Il secondo elemento è `v[1]`.', '5 + 20 + 20 = 45.'], start=stub([('int somma3(void)', '0')], 'printf("%d\\n", somma3());')),
 L('02-scorrere', 'Scorrere un array',
   """Si scorre con un `for` sugli indici. La lunghezza di un array (solo dove è dichiarato!) si calcola con `sizeof`:

```c
int v[] = {3, 1, 4, 1, 5};
int n = sizeof v / sizeof v[0];   // 5
for (int i = 0; i < n; i++) {
    printf("%d\\n", v[i]);
}
```""",
   'int v[] = {2, 4, 6};\nint n = sizeof v / sizeof v[0];\nprintf("%d elementi\\n", n);',
   'Completa `int quanti_pari(void)`: con l\'array `int v[] = {3, 8, 12, 7, 10, 1};` conta quanti numeri pari ci sono, calcolando la lunghezza con `sizeof`.',
   prog('int quanti_pari(void) {\n    int v[] = {3, 8, 12, 7, 10, 1};\n    int n = sizeof v / sizeof v[0];\n    int c = 0;\n    for (int i = 0; i < n; i++) {\n        if (v[i] % 2 == 0) c++;\n    }\n    return c;\n}', 'printf("%d\\n", quanti_pari());'),
   'eq_int("pari", quanti_pari(), 3);',
   ['`int n = sizeof v / sizeof v[0];`', 'Un contatore che aumenta se `v[i] % 2 == 0`.'], start=stub([('int quanti_pari(void)', '0')], 'printf("%d\\n", quanti_pari());')),
 L('03-parametri', 'Passare un array a una funzione',
   """Quando passi un array a una funzione, lei **non sa** quanto è lungo: bisogna passare anche la lunghezza. In compenso la funzione lavora sull'array **originale** (non su una copia).

```c
int somma(const int v[], int n) {
    int s = 0;
    for (int i = 0; i < n; i++) s += v[i];
    return s;
}
```

`const` promette che la funzione non lo modifica.""",
   'void azzera(int v[], int n) {\n    for (int i = 0; i < n; i++) v[i] = 0;\n}',
   'Scrivi `double media(const int v[], int n)` (n > 0).',
   prog('double media(const int v[], int n) {\n    int s = 0;\n    for (int i = 0; i < n; i++) s += v[i];\n    return (double)s / n;\n}', 'int v[] = {6, 7};\nprintf("%.1f\\n", media(v, 2));'),
   'int a[] = {6, 7, 8, 10};\neq_double("4 voti", media(a, 4), 7.75);\nint b[] = {5};\neq_double("uno", media(b, 1), 5.0);',
   ['Somma con un `for`, poi dividi.', 'Il cast: `(double)s / n`.'], start=stub([('double media(const int v[], int n)', '0')], 'int v[] = {6, 7};\nprintf("%.1f\\n", media(v, 2));')),
 L('04-cercare', 'Cercare e modificare',
   """Una funzione può **modificare** l'array che riceve:

```c
void raddoppia(int v[], int n) {
    for (int i = 0; i < n; i++) v[i] *= 2;
}
```""",
   'int v[] = {1, 2, 3};\nfor (int i = 0; i < 3; i++) v[i] *= 10;\nprintf("%d\\n", v[2]);',
   'Scrivi `int indice_massimo(const int v[], int n)` (la posizione del valore più grande, la prima a parità) e `void limita(int v[], int n, int max)` che abbassa a `max` i valori più grandi.',
   prog('int indice_massimo(const int v[], int n) {\n    int im = 0;\n    for (int i = 1; i < n; i++) {\n        if (v[i] > v[im]) im = i;\n    }\n    return im;\n}\n\nvoid limita(int v[], int n, int max) {\n    for (int i = 0; i < n; i++) {\n        if (v[i] > max) v[i] = max;\n    }\n}', 'int v[] = {3, 9, 4};\nprintf("%d\\n", indice_massimo(v, 3));'),
   'int v[] = {3, 9, 4, 9};\neq_int("indice", indice_massimo(v, 4), 1);\nlimita(v, 4, 5);\neq_int("v[1]", v[1], 5);\neq_int("v[2]", v[2], 4);\neq_int("v[3]", v[3], 5);',
   ['In `indice_massimo` tieni l\'indice, non il valore.', '`limita` cambia direttamente `v[i]`.'], start=stub([('int indice_massimo(const int v[], int n)', '-1'), ('void limita(int v[], int n, int max)', None)], 'int v[] = {3, 9, 4};\nprintf("%d\\n", indice_massimo(v, 3));')),
 L('05-matrici', 'Matrici',
   """Un array di array è una **matrice**: `int m[righe][colonne]`.

```c
int m[2][3] = {
    {1, 2, 3},
    {4, 5, 6},
};
m[1][2]   // 6 (riga 1, colonna 2)
```

Passandola a una funzione, il numero di colonne va scritto: `int f(int m[][3], int righe)`.""",
   'int g[2][2] = {{1, 2}, {3, 4}};\nprintf("%d\\n", g[0][1] + g[1][0]);',
   'Scrivi `int traccia(int m[3][3])`: la somma della diagonale principale (`m[0][0] + m[1][1] + m[2][2]`), con un ciclo.',
   prog('int traccia(int m[3][3]) {\n    int s = 0;\n    for (int i = 0; i < 3; i++) s += m[i][i];\n    return s;\n}', 'int m[3][3] = {{1, 0, 0}, {0, 2, 0}, {0, 0, 3}};\nprintf("%d\\n", traccia(m));'),
   'int m[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};\neq_int("traccia", traccia(m), 15);\nint z[3][3] = {{0}};\neq_int("zeri", traccia(z), 0);',
   ['Sulla diagonale riga e colonna coincidono.', '`s += m[i][i];`'], start=stub([('int traccia(int m[3][3])', '-1')], 'int m[3][3] = {{1, 0, 0}, {0, 2, 0}, {0, 0, 3}};\nprintf("%d\\n", traccia(m));')),
 L('06-ordinare', 'Ordinare a mano',
   """Il **bubble sort** è il modo più semplice di ordinare: confronta ogni coppia di vicini e li scambia se sono nell'ordine sbagliato; ripetendo, i valori grandi "salgono" in fondo.

```c
int tmp = v[j];
v[j] = v[j + 1];
v[j + 1] = tmp;     // scambio
```""",
   'int a = 5, b = 2;\nint tmp = a;\na = b;\nb = tmp;\nprintf("%d %d\\n", a, b);',
   'Scrivi `void ordina(int v[], int n)` con il bubble sort (crescente).',
   prog('void ordina(int v[], int n) {\n    for (int i = 0; i < n - 1; i++) {\n        for (int j = 0; j < n - 1 - i; j++) {\n            if (v[j] > v[j + 1]) {\n                int tmp = v[j];\n                v[j] = v[j + 1];\n                v[j + 1] = tmp;\n            }\n        }\n    }\n}', 'int v[] = {3, 1, 2};\nordina(v, 3);\nprintf("%d %d %d\\n", v[0], v[1], v[2]);'),
   'int v[] = {5, 2, 9, 1, 5, 6};\nordina(v, 6);\nint ok = 1;\nfor (int i = 0; i < 5; i++) if (v[i] > v[i + 1]) ok = 0;\ncheck("ordinato", ok, "l\'array non è in ordine crescente");\neq_int("primo", v[0], 1);\neq_int("ultimo", v[5], 9);',
   ['Due cicli annidati.', 'Scambia quando `v[j] > v[j + 1]`.'], start=stub([('void ordina(int v[], int n)', None)], 'int v[] = {3, 1, 2};\nordina(v, 3);\nprintf("%d %d %d\\n", v[0], v[1], v[2]);')),
], B('Boss: il quartiermastro', 'Il quartiermastro conta l\'inventario della nave.', [
   ('Scrivi `int conta(const int v[], int n, int x)`: quante volte compare x.', 'int v[] = {1, 3, 1, 1, 2};\neq_int("tre 1", conta(v, 5, 1), 3);\neq_int("nessun 9", conta(v, 5, 9), 0);', ['Un contatore e un `for`.', 'Confronta `v[i] == x`.']),
   ('Scrivi `void inverti(int v[], int n)`: rovescia l\'array sul posto.', 'int v[] = {1, 2, 3, 4, 5};\ninverti(v, 5);\neq_int("primo", v[0], 5);\neq_int("centro", v[2], 3);\neq_int("ultimo", v[4], 1);', ['Scambia `v[i]` con `v[n - 1 - i]`.', 'Solo fino a metà: `i < n / 2`.']),
   ('Scrivi `int somma_righe_max(int m[][4], int righe)`: la somma più alta tra le righe.', 'int m[3][4] = {{1, 1, 1, 1}, {5, 0, 0, 5}, {2, 2, 2, 2}};\neq_int("max", somma_righe_max(m, 3), 10);', ['Per ogni riga calcola la somma.', 'Tieni la migliore; parti dalla prima riga.']),
 ], prog('int conta(const int v[], int n, int x) {\n    int c = 0;\n    for (int i = 0; i < n; i++) if (v[i] == x) c++;\n    return c;\n}\n\nvoid inverti(int v[], int n) {\n    for (int i = 0; i < n / 2; i++) {\n        int t = v[i];\n        v[i] = v[n - 1 - i];\n        v[n - 1 - i] = t;\n    }\n}\n\nint somma_righe_max(int m[][4], int righe) {\n    int best = 0;\n    for (int r = 0; r < righe; r++) {\n        int s = 0;\n        for (int c = 0; c < 4; c++) s += m[r][c];\n        if (r == 0 || s > best) best = s;\n    }\n    return best;\n}', 'int v[] = {1, 2, 1};\nprintf("%d\\n", conta(v, 3, 1));'),
   prog('// scrivi qui le funzioni', 'printf("inventario\\n");')))

# ------------------------------------------------------------ 6
sec('Puntatori', '& e *, passare per indirizzo, più risultati, aritmetica, array e puntatori, NULL', [
 O('01-indirizzi', 'Indirizzi e puntatori',
   """Ogni variabile sta in memoria a un **indirizzo**. `&x` è l'indirizzo di x; un **puntatore** (`int *p`) è una variabile che contiene un indirizzo. `*p` è "la variabile puntata":

```c
int x = 5;
int *p = &x;   // p punta a x
*p = 9;        // ora x vale 9
```""",
   'int vite = 3;\nint *p = &vite;\n*p -= 1;\nprintf("%d\\n", vite);',
   'Crea `int oro = 10;` e un puntatore `p` a `oro`; **usando solo `p`** aggiungi 5 e poi raddoppia; infine stampa `oro` (deve stampare `30`).',
   prog(main='int oro = 10;\nint *p = &oro;\n*p += 5;\n*p *= 2;\nprintf("%d\\n", oro);'),
   '30',
   ['`int *p = &oro;`', '`*p += 5;` cambia proprio `oro`.']),
 L('02-scambia', 'Modificare le variabili di chi chiama',
   """I parametri sono copie, quindi una funzione non può cambiare le variabili di chi la chiama… a meno di ricevere il loro **indirizzo**:

```c
void azzera(int *n) {
    *n = 0;
}
int x = 5;
azzera(&x);   // ora x vale 0
```""",
   'void raddoppia(int *n) {\n    *n *= 2;\n}',
   'Scrivi `void scambia(int *a, int *b)`.',
   prog('void scambia(int *a, int *b) {\n    int t = *a;\n    *a = *b;\n    *b = t;\n}', 'int x = 1, y = 2;\nscambia(&x, &y);\nprintf("%d %d\\n", x, y);'),
   'int x = 1, y = 2;\nscambia(&x, &y);\neq_int("x", x, 2);\neq_int("y", y, 1);',
   ['Serve una variabile d\'appoggio: `int t = *a;`', 'Poi `*a = *b; *b = t;`'], start=stub([('void scambia(int *a, int *b)', None)], 'int x = 1, y = 2;\nscambia(&x, &y);\nprintf("%d %d\\n", x, y);')),
 L('03-piu-risultati', 'Più risultati con i puntatori',
   """Una funzione C restituisce un solo valore. Per "restituirne" di più si passano dei puntatori in cui scrivere i risultati (*parametri di uscita*):

```c
void divmod(int a, int b, int *q, int *r) {
    *q = a / b;
    *r = a % b;
}
int q, r;
divmod(17, 5, &q, &r);
```""",
   'void dimezza(int n, int *meta, int *avanzo) {\n    *meta = n / 2;\n    *avanzo = n % 2;\n}',
   'Scrivi `void min_max(const int v[], int n, int *min, int *max)`.',
   prog('void min_max(const int v[], int n, int *min, int *max) {\n    *min = *max = v[0];\n    for (int i = 1; i < n; i++) {\n        if (v[i] < *min) *min = v[i];\n        if (v[i] > *max) *max = v[i];\n    }\n}', 'int v[] = {3, 9, 1};\nint lo, hi;\nmin_max(v, 3, &lo, &hi);\nprintf("%d %d\\n", lo, hi);'),
   'int v[] = {3, 9, 1, 7};\nint lo = 0, hi = 0;\nmin_max(v, 4, &lo, &hi);\neq_int("minimo", lo, 1);\neq_int("massimo", hi, 9);',
   ['Parti da `*min = *max = v[0];`', 'Confronta con `*min` e `*max` nel ciclo.'], start=stub([('void min_max(const int v[], int n, int *min, int *max)', None)], 'int v[] = {3, 9, 1};\nint lo, hi;\nmin_max(v, 3, &lo, &hi);\nprintf("%d %d\\n", lo, hi);')),
 L('04-aritmetica', 'Puntatori e array',
   """Il nome di un array è (quasi) un puntatore al suo primo elemento. `p + 1` punta all'elemento **successivo** e `*(p + i)` è lo stesso di `p[i]`:

```c
int v[] = {10, 20, 30};
int *p = v;
*(p + 2)    // 30
p++;        // ora punta a v[1]
```""",
   'int v[] = {10, 20, 30};\nint *p = v;\np++;\nprintf("%d\\n", *p);',
   'Scrivi `int somma_puntatori(const int *inizio, const int *fine)`: somma gli elementi da `inizio` incluso a `fine` escluso, facendo avanzare un puntatore (senza indici).',
   prog('int somma_puntatori(const int *inizio, const int *fine) {\n    int s = 0;\n    for (const int *p = inizio; p < fine; p++) {\n        s += *p;\n    }\n    return s;\n}', 'int v[] = {1, 2, 3};\nprintf("%d\\n", somma_puntatori(v, v + 3));'),
   'int v[] = {1, 2, 3, 4, 5};\neq_int("tutti", somma_puntatori(v, v + 5), 15);\neq_int("in mezzo", somma_puntatori(v + 1, v + 3), 5);\neq_int("nessuno", somma_puntatori(v, v), 0);',
   ['`for (const int *p = inizio; p < fine; p++)`', 'Somma `*p`.'], start=stub([('int somma_puntatori(const int *inizio, const int *fine)', '-1')], 'int v[] = {1, 2, 3};\nprintf("%d\\n", somma_puntatori(v, v + 3));')),
 L('05-null', 'Il puntatore NULL',
   """`NULL` è un puntatore che **non punta a niente**. Si usa per dire "non trovato" o "non c'è"; prima di usare `*p` bisogna controllare che non sia `NULL`!

```c
int *trova(int v[], int n, int x) {
    for (int i = 0; i < n; i++)
        if (v[i] == x) return &v[i];
    return NULL;
}
```""",
   'int *p = NULL;\nif (p == NULL) printf("niente\\n");',
   'Scrivi `int *primo_negativo(int v[], int n)`: l\'indirizzo del primo numero negativo, oppure `NULL`.',
   prog('int *primo_negativo(int v[], int n) {\n    for (int i = 0; i < n; i++) {\n        if (v[i] < 0) return &v[i];\n    }\n    return NULL;\n}', 'int v[] = {3, -2, 5};\nint *p = primo_negativo(v, 3);\nif (p) printf("%d\\n", *p);'),
   'int v[] = {3, -2, 5, -7};\nint *p = primo_negativo(v, 4);\ncheck("trovato", p == &v[1], "deve puntare a v[1]");\nif (p) *p = 0;\neq_int("modificabile", v[1], 0);\nint w[] = {1, 2};\ncheck("non trovato", primo_negativo(w, 2) == NULL, "senza negativi serve NULL");',
   ['`return &v[i];` restituisce l\'indirizzo.', 'Alla fine `return NULL;`'], start=stub([('int *primo_negativo(int v[], int n)', 'v')], 'int v[] = {3, -2, 5};\nint *p = primo_negativo(v, 3);\nif (p) printf("%d\\n", *p);')),
], B('Boss: il ladro di puntatori', 'Il ladro sposta i valori in memoria.', [
   ('Scrivi `void ruota3(int *a, int *b, int *c)`: a prende il valore di b, b quello di c, c quello di a.', 'int x = 1, y = 2, z = 3;\nruota3(&x, &y, &z);\neq_int("x", x, 2);\neq_int("y", y, 3);\neq_int("z", z, 1);', ['Salva `*a` in una variabile.', 'Poi `*a = *b; *b = *c; *c = t;`']),
   ('Scrivi `int statistiche(const int v[], int n, int *somma, double *media)`: scrive somma e media e restituisce 1; se n è 0 restituisce 0 senza scrivere nulla.', 'int v[] = {2, 4, 9};\nint s = 0;\ndouble m = 0;\neq_int("ok", statistiche(v, 3, &s, &m), 1);\neq_int("somma", s, 15);\neq_double("media", m, 5.0);\neq_int("vuoto", statistiche(v, 0, &s, &m), 0);', ['Controlla subito `n == 0`.', '`*media = (double)*somma / n;`']),
   ('Scrivi `int *massimo(int *inizio, int *fine)`: il puntatore al valore più grande tra inizio e fine (escluso), `NULL` se vuoto.', 'int v[] = {4, 8, 2};\ncheck("massimo", massimo(v, v + 3) == &v[1], "deve puntare a v[1]");\ncheck("vuoto", massimo(v, v) == NULL, "con zero elementi serve NULL");', ['Se `inizio == fine` restituisci `NULL`.', 'Tieni il puntatore migliore e avanza con `p++`.']),
 ], prog('void ruota3(int *a, int *b, int *c) {\n    int t = *a;\n    *a = *b;\n    *b = *c;\n    *c = t;\n}\n\nint statistiche(const int v[], int n, int *somma, double *media) {\n    if (n == 0) return 0;\n    *somma = 0;\n    for (int i = 0; i < n; i++) *somma += v[i];\n    *media = (double)*somma / n;\n    return 1;\n}\n\nint *massimo(int *inizio, int *fine) {\n    if (inizio == fine) return NULL;\n    int *m = inizio;\n    for (int *p = inizio; p < fine; p++) {\n        if (*p > *m) m = p;\n    }\n    return m;\n}', 'int x = 1, y = 2, z = 3;\nruota3(&x, &y, &z);\nprintf("%d %d %d\\n", x, y, z);'),
   prog('// scrivi qui le funzioni', 'printf("puntatori\\n");')))

# ------------------------------------------------------------ 7
sec('Stringhe', 'char e \\0, lunghezza a mano, string.h, ctype.h, modificare sul posto, sprintf e atoi', [
 L('01-char', 'Caratteri e stringhe',
   """Un `char` è un singolo carattere, tra apici: `'a'`. In realtà è un piccolo numero (il codice ASCII), quindi si può fare aritmetica: `'a' + 1` è `'b'`.

Una **stringa** è un array di `char` che finisce con il carattere speciale `'\\0'` (il terminatore):

```c
char nome[] = "Ada";   // {'A', 'd', 'a', '\\0'}: 4 char
printf("%c\\n", nome[0]);   // %c stampa un char
```""",
   "char c = 'A';\nprintf(\"%c %d\\n\", c, c);",
   'Scrivi `char successivo(char c)`: la lettera dopo (`\'a\'` → `\'b\'`), ma dopo `\'z\'` torna `\'a\'`.',
   prog("char successivo(char c) {\n    if (c == 'z') return 'a';\n    return c + 1;\n}", "printf(\"%c\\n\", successivo('a'));"),
   "eq_int(\"a\", successivo('a'), 'b');\neq_int(\"m\", successivo('m'), 'n');\neq_int(\"z\", successivo('z'), 'a');",
   ["Caso speciale: `if (c == 'z') return 'a';`", 'Altrimenti `c + 1`.'], start=stub([('char successivo(char c)', "'?'")], "printf(\"%c\\n\", successivo('a'));")),
 L('02-lunghezza', 'Lunghezza a mano',
   """Per sapere quanto è lunga una stringa si contano i caratteri fino al `'\\0'`. Una stringa passata a una funzione è un `const char *`:

```c
for (int i = 0; s[i] != '\\0'; i++) {
    ...
}
```""",
   "const char *s = \"pixel\";\nint i = 0;\nwhile (s[i] != '\\0') i++;\nprintf(\"%d\\n\", i);",
   'Scrivi `int conta_char(const char *s, char c)`: quante volte compare il carattere c (senza usare librerie).',
   prog("int conta_char(const char *s, char c) {\n    int n = 0;\n    for (int i = 0; s[i] != '\\0'; i++) {\n        if (s[i] == c) n++;\n    }\n    return n;\n}", "printf(\"%d\\n\", conta_char(\"banana\", 'a'));"),
   "eq_int(\"banana\", conta_char(\"banana\", 'a'), 3);\neq_int(\"nessuna\", conta_char(\"ciao\", 'z'), 0);\neq_int(\"vuota\", conta_char(\"\", 'a'), 0);",
   ["Scorri finché `s[i] != '\\0'`.", 'Confronta `s[i] == c`.'], start=stub([('int conta_char(const char *s, char c)', '-1')], "printf(\"%d\\n\", conta_char(\"banana\", 'a'));")),
 L('03-string-h', 'La libreria string.h',
   """`string.h` ha le funzioni pronte per le stringhe:

| | |
|---|---|
| `strlen(s)` | lunghezza (senza `\\0`) |
| `strcmp(a, b)` | 0 se uguali, <0 o >0 secondo l'ordine alfabetico |
| `strcpy(dest, src)` | copia |
| `strcat(dest, src)` | aggiunge in fondo |

`dest` deve essere un array **abbastanza grande**!""",
   'char s[20] = "Ciao";\nstrcat(s, ", Ada");\nprintf("%s (%zu)\\n", s, strlen(s));',
   'Scrivi `void saluto(char *dest, const char *nome)`: scrive in `dest` il testo `Ciao, NOME!` con `strcpy` e `strcat`.',
   prog('void saluto(char *dest, const char *nome) {\n    strcpy(dest, "Ciao, ");\n    strcat(dest, nome);\n    strcat(dest, "!");\n}', 'char b[50];\nsaluto(b, "Ada");\nprintf("%s\\n", b);', ('stdio.h', 'string.h')),
   'char b[50];\nsaluto(b, "Ada");\neq_str("Ada", b, "Ciao, Ada!");\nsaluto(b, "Bob");\neq_str("Bob", b, "Ciao, Bob!");',
   ['Prima `strcpy(dest, "Ciao, ");`', 'Poi due `strcat`.'], start=stub([('void saluto(char *dest, const char *nome)', None)], 'char b[50];\nsaluto(b, "Ada");\nprintf("%s\\n", b);', ('stdio.h', 'string.h'))),
 L('04-ctype', 'Lettere, cifre, maiuscole: ctype.h',
   """`ctype.h` riconosce e trasforma i caratteri:

```c
isdigit('7')   // vero
isalpha('x')   // vero
isspace(' ')   // vero
toupper('a')   // 'A'
tolower('Q')   // 'q'
```""",
   "printf(\"%c%c\\n\", toupper('o'), toupper('k'));",
   'Scrivi `int conta_cifre(const char *s)`: quante cifre contiene il testo.',
   prog('int conta_cifre(const char *s) {\n    int n = 0;\n    for (int i = 0; s[i]; i++) {\n        if (isdigit((unsigned char)s[i])) n++;\n    }\n    return n;\n}', 'printf("%d\\n", conta_cifre("R2-D2"));', ('ctype.h', 'stdio.h')),
   'eq_int("R2-D2", conta_cifre("R2-D2"), 2);\neq_int("data", conta_cifre("3/12/2026"), 7);\neq_int("nessuna", conta_cifre("ciao"), 0);',
   ['`if (isdigit(s[i])) n++;`', '`s[i]` da solo è vero finché non arriva il `\\0`.'], start=stub([('int conta_cifre(const char *s)', '-1')], 'printf("%d\\n", conta_cifre("R2-D2"));', ('ctype.h', 'stdio.h'))),
 L('05-sul-posto', 'Modificare una stringa sul posto',
   """Una stringa in un array (`char s[] = "ciao";`) si può modificare carattere per carattere. Attenzione: un testo scritto direttamente (`"ciao"`) passato come `char *` **non** si può modificare!

```c
char s[] = "ciao";
s[0] = 'C';      // "Ciao"
```""",
   "char s[] = \"gatto\";\ns[0] = 'p';\nprintf(\"%s\\n\", s);",
   'Scrivi `void titolo(char *s)`: mette in maiuscolo la prima lettera di ogni parola e in minuscolo le altre (`"il DRAGO rosso"` → `"Il Drago Rosso"`).',
   prog("void titolo(char *s) {\n    int inizio = 1;\n    for (int i = 0; s[i]; i++) {\n        unsigned char c = s[i];\n        if (isspace(c)) {\n            inizio = 1;\n        } else {\n            s[i] = inizio ? toupper(c) : tolower(c);\n            inizio = 0;\n        }\n    }\n}", 'char s[] = "il DRAGO rosso";\ntitolo(s);\nprintf("%s\\n", s);', ('ctype.h', 'stdio.h')),
   'char a[] = "il DRAGO rosso";\ntitolo(a);\neq_str("frase", a, "Il Drago Rosso");\nchar b[] = "  bit  farm";\ntitolo(b);\neq_str("spazi", b, "  Bit  Farm");',
   ['Una variabile `inizio` dice se sei all\'inizio di una parola.', 'Dopo uno spazio, `inizio = 1`.'], start=stub([('void titolo(char *s)', None)], 'char s[] = "il DRAGO rosso";\ntitolo(s);\nprintf("%s\\n", s);', ('ctype.h', 'stdio.h'))),
 L('06-sprintf', 'Numeri e testo: snprintf e atoi',
   """- `snprintf(buf, dimensione, formato, ...)` è come `printf`, ma scrive in un array (senza mai superarne la dimensione)
- `atoi("42")` (da `stdlib.h`) converte un testo in intero

```c
char buf[32];
snprintf(buf, sizeof buf, "%d punti", 150);
int n = atoi("12") + 1;   // 13
```""",
   'char b[20];\nsnprintf(b, sizeof b, "lv%d", 7);\nprintf("%s %d\\n", b, atoi("41") + 1);',
   'Scrivi `void orario(char *buf, int dim, int secondi)` che scrive l\'ora nel formato `HH:MM:SS` con gli zeri (`%02d`): 3725 → `"01:02:05"`.',
   prog('void orario(char *buf, int dim, int secondi) {\n    snprintf(buf, dim, "%02d:%02d:%02d", secondi / 3600, secondi / 60 % 60, secondi % 60);\n}', 'char b[16];\norario(b, sizeof b, 3725);\nprintf("%s\\n", b);'),
   'char b[16];\norario(b, sizeof b, 3725);\neq_str("3725", b, "01:02:05");\norario(b, sizeof b, 0);\neq_str("zero", b, "00:00:00");\norario(b, sizeof b, 86399);\neq_str("fine giornata", b, "23:59:59");',
   ['`%02d` stampa almeno due cifre con lo zero davanti.', 'Minuti: `secondi / 60 % 60`.'], start=stub([('void orario(char *buf, int dim, int secondi)', None)], 'char b[16];\norario(b, sizeof b, 3725);\nprintf("%s\\n", b);')),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `void rovescia(char *s)`: rovescia la stringa sul posto.', 'char s[] = "pixel";\nrovescia(s);\neq_str("pixel", s, "lexip");\nchar v[] = "";\nrovescia(v);\neq_str("vuota", v, "");', ['Usa `strlen` e scambia `s[i]` con `s[n - 1 - i]`.', 'Solo fino a metà.']),
   ('Scrivi `int palindroma(const char *s)`: 1 se si legge uguale al contrario ignorando maiuscole e spazi.', 'eq_int("Anna", palindroma("Anna"), 1);\neq_int("frase", palindroma("I topi non avevano nipoti"), 1);\neq_int("no", palindroma("pixel"), 0);', ['Due indici, uno dall\'inizio e uno dalla fine.', 'Salta gli spazi con `isspace` e confronta con `tolower`.']),
   ('Scrivi `int conta_parole(const char *s)`: le parole separate da uno o più spazi.', 'eq_int("tre", conta_parole("il drago rosso"), 3);\neq_int("spazi", conta_parole("  ciao   mondo "), 2);\neq_int("vuota", conta_parole(""), 0);', ['Conta quando passi da spazio a non-spazio.', 'Una variabile "dentro una parola".']),
 ], prog("void rovescia(char *s) {\n    int n = strlen(s);\n    for (int i = 0; i < n / 2; i++) {\n        char t = s[i];\n        s[i] = s[n - 1 - i];\n        s[n - 1 - i] = t;\n    }\n}\n\nint palindroma(const char *s) {\n    int i = 0, j = strlen(s) - 1;\n    while (i < j) {\n        if (isspace((unsigned char)s[i])) { i++; continue; }\n        if (isspace((unsigned char)s[j])) { j--; continue; }\n        if (tolower((unsigned char)s[i]) != tolower((unsigned char)s[j])) return 0;\n        i++;\n        j--;\n    }\n    return 1;\n}\n\nint conta_parole(const char *s) {\n    int n = 0, dentro = 0;\n    for (int i = 0; s[i]; i++) {\n        if (isspace((unsigned char)s[i])) dentro = 0;\n        else if (!dentro) {\n            dentro = 1;\n            n++;\n        }\n    }\n    return n;\n}", 'printf("%d\\n", conta_parole("il drago rosso"));', ('ctype.h', 'stdio.h', 'string.h')),
   prog('// scrivi qui le funzioni', 'printf("pergamene\\n");', ('ctype.h', 'stdio.h', 'string.h'))))

# ------------------------------------------------------------ 8
sec('Struct', 'struct, typedef, array di struct, puntatori e ->, struct annidate', [
 L('01-struct', 'Struct: dati insieme',
   """Una **struct** raggruppa campi di tipi diversi:

```c
struct Eroe {
    char nome[20];
    int vita;
};

struct Eroe ada = {"Ada", 100};
ada.vita -= 10;
printf("%s %d\\n", ada.nome, ada.vita);
```""",
   'struct Punto {\n    int x, y;\n};\n\nstruct Punto p = {3, 4};',
   'Data la `struct Punto`, scrivi `int distanza_manhattan(struct Punto a, struct Punto b)`: `|ax - bx| + |ay - by|` (`abs` è in `stdlib.h`).',
   prog('struct Punto {\n    int x, y;\n};\n\nint distanza_manhattan(struct Punto a, struct Punto b) {\n    return abs(a.x - b.x) + abs(a.y - b.y);\n}', 'struct Punto a = {0, 0}, b = {3, 4};\nprintf("%d\\n", distanza_manhattan(a, b));', ('stdio.h', 'stdlib.h')),
   'struct Punto a = {1, 2}, b = {4, -2};\neq_int("distanza", distanza_manhattan(a, b), 7);\neq_int("stesso punto", distanza_manhattan(a, a), 0);',
   ['I campi si leggono con il punto: `a.x`.', '`abs(a.x - b.x) + abs(a.y - b.y)`'], start=stub([('int distanza_manhattan(struct Punto a, struct Punto b)', '-1')], 'struct Punto a = {0, 0}, b = {3, 4};\nprintf("%d\\n", distanza_manhattan(a, b));', ('stdio.h', 'stdlib.h'), extra='struct Punto {\n    int x, y;\n};')),
 L('02-typedef', 'Nomi più corti: typedef',
   """`typedef` dà un nome nuovo a un tipo, così non serve scrivere `struct` ogni volta:

```c
typedef struct {
    double re, im;
} Complesso;

Complesso z = {1.0, 2.0};
```

Si può anche restituire una struct da una funzione.""",
   'typedef struct {\n    int b, h;\n} Rett;\n\nRett r = {.b = 3, .h = 4};',
   'Definisci con `typedef` il tipo `Vettore` (campi `double x, y`) e scrivi `Vettore somma(Vettore a, Vettore b)` e `double lunghezza(Vettore v)` (usa `sqrt`).',
   prog('typedef struct {\n    double x, y;\n} Vettore;\n\nVettore somma(Vettore a, Vettore b) {\n    Vettore r = {a.x + b.x, a.y + b.y};\n    return r;\n}\n\ndouble lunghezza(Vettore v) {\n    return sqrt(v.x * v.x + v.y * v.y);\n}', 'Vettore v = {3, 4};\nprintf("%.1f\\n", lunghezza(v));', ('math.h', 'stdio.h')),
   'Vettore a = {1, 2}, b = {2, 2};\nVettore s = somma(a, b);\neq_double("x", s.x, 3);\neq_double("y", s.y, 4);\neq_double("lunghezza", lunghezza(s), 5);',
   ['`typedef struct { double x, y; } Vettore;`', '`sqrt(v.x * v.x + v.y * v.y)`'], start=prog('// scrivi qui il tipo Vettore e le funzioni', 'printf("vettori\\n");', ('math.h', 'stdio.h'))),
 L('03-array-struct', 'Array di struct',
   """Le struct si possono mettere in un array, come qualsiasi altro tipo:

```c
typedef struct {
    const char *nome;
    int prezzo;
} Oggetto;

Oggetto zaino[] = {{"spada", 50}, {"mela", 1}};
zaino[0].prezzo   // 50
```""",
   'typedef struct {\n    const char *nome;\n    int voto;\n} Studente;\n\nStudente c[] = {{"Ada", 9}, {"Bob", 6}};',
   'Dato il tipo `Oggetto`, scrivi `const char *piu_caro(const Oggetto v[], int n)`: il nome dell\'oggetto con il prezzo più alto.',
   prog('typedef struct {\n    const char *nome;\n    int prezzo;\n} Oggetto;\n\nconst char *piu_caro(const Oggetto v[], int n) {\n    int m = 0;\n    for (int i = 1; i < n; i++) {\n        if (v[i].prezzo > v[m].prezzo) m = i;\n    }\n    return v[m].nome;\n}', 'Oggetto z[] = {{"spada", 50}, {"arco", 70}};\nprintf("%s\\n", piu_caro(z, 2));'),
   'Oggetto z[] = {{"spada", 50}, {"arco", 70}, {"mela", 1}};\neq_str("più caro", piu_caro(z, 3), "arco");\neq_str("uno solo", piu_caro(z + 2, 1), "mela");',
   ['Tieni l\'indice del migliore.', '`v[i].prezzo` è il prezzo dell\'i-esimo.'], start=stub([('const char *piu_caro(const Oggetto v[], int n)', '""')], 'Oggetto z[] = {{"spada", 50}, {"arco", 70}};\nprintf("%s\\n", piu_caro(z, 2));', extra='typedef struct {\n    const char *nome;\n    int prezzo;\n} Oggetto;')),
 L('04-freccia', 'Puntatori a struct: ->',
   """Per modificare una struct in una funzione si passa il suo indirizzo. Con un puntatore, i campi si raggiungono con la **freccia** `->` (che è lo stesso di `(*p).campo`):

```c
void cura(Eroe *e, int n) {
    e->vita += n;
}
cura(&ada, 20);
```""",
   'typedef struct {\n    int n;\n} Contatore;\n\nvoid incrementa(Contatore *c) {\n    c->n++;\n}',
   'Dato il tipo `Eroe`, scrivi `void colpito(Eroe *e, int danno)` (vita minima 0) e `int vivo(const Eroe *e)`.',
   prog('typedef struct {\n    char nome[20];\n    int vita;\n} Eroe;\n\nvoid colpito(Eroe *e, int danno) {\n    e->vita -= danno;\n    if (e->vita < 0) e->vita = 0;\n}\n\nint vivo(const Eroe *e) {\n    return e->vita > 0;\n}', 'Eroe a = {"Ada", 100};\ncolpito(&a, 30);\nprintf("%d\\n", a.vita);'),
   'Eroe a = {"Ada", 100};\ncolpito(&a, 30);\neq_int("colpo", a.vita, 70);\ncheck("vivo", vivo(&a), "con 70 PV è vivo");\ncolpito(&a, 500);\neq_int("minimo 0", a.vita, 0);\ncheck("sconfitto", !vivo(&a), "con 0 PV non è vivo");',
   ['`e->vita -= danno;`', 'Poi controlla se è sceso sotto zero.'], start=stub([('void colpito(Eroe *e, int danno)', None), ('int vivo(const Eroe *e)', '-1')], 'Eroe a = {"Ada", 100};\ncolpito(&a, 30);\nprintf("%d\\n", a.vita);', extra='typedef struct {\n    char nome[20];\n    int vita;\n} Eroe;')),
 L('05-annidate', 'Struct dentro struct',
   """Un campo può essere a sua volta una struct:

```c
typedef struct { int x, y; } Punto;
typedef struct {
    Punto alto_sx;
    int lato;
} Quadrato;

Quadrato q = {{0, 0}, 5};
q.alto_sx.x   // 0
```""",
   'typedef struct { int g, m, a; } Data;\ntypedef struct {\n    const char *titolo;\n    Data uscita;\n} Gioco;',
   'Con i tipi `Punto` e `Rettangolo` (angolo in basso a sinistra `min` e in alto a destra `max`), scrivi `int contiene(const Rettangolo *r, Punto p)`: 1 se il punto è dentro o sul bordo.',
   prog('typedef struct {\n    int x, y;\n} Punto;\n\ntypedef struct {\n    Punto min, max;\n} Rettangolo;\n\nint contiene(const Rettangolo *r, Punto p) {\n    return p.x >= r->min.x && p.x <= r->max.x && p.y >= r->min.y && p.y <= r->max.y;\n}', 'Rettangolo r = {{0, 0}, {10, 5}};\nPunto p = {3, 3};\nprintf("%d\\n", contiene(&r, p));'),
   'Rettangolo r = {{0, 0}, {10, 5}};\nPunto dentro = {3, 3}, bordo = {10, 0}, fuori = {11, 2}, sotto = {5, -1};\neq_int("dentro", contiene(&r, dentro), 1);\neq_int("bordo", contiene(&r, bordo), 1);\neq_int("fuori", contiene(&r, fuori), 0);\neq_int("sotto", contiene(&r, sotto), 0);',
   ['`r->min.x` è la x dell\'angolo minimo.', 'Quattro confronti uniti da `&&`.'], start=stub([('int contiene(const Rettangolo *r, Punto p)', '-1')], 'Rettangolo r = {{0, 0}, {10, 5}};\nPunto p = {3, 3};\nprintf("%d\\n", contiene(&r, p));', extra='typedef struct {\n    int x, y;\n} Punto;\n\ntypedef struct {\n    Punto min, max;\n} Rettangolo;')),
], B('Boss: l\'arena delle struct', 'Nell\'arena combattono struct.', [
   ('Definisci `Combattente` (`const char *nome; int vita; int forza;`) e scrivi `void subisci(Combattente *c, int d)` (vita minima 0) e `void colpisci(const Combattente *a, Combattente *b)`.', 'Combattente a = {"A", 30, 10}, b = {"B", 15, 4};\ncolpisci(&a, &b);\neq_int("colpo", b.vita, 5);\nsubisci(&b, 100);\neq_int("minimo 0", b.vita, 0);', ['`b->vita` cala di `a->forza`.', 'Riusa `subisci` dentro `colpisci`.']),
   ('Scrivi `const char *duello(Combattente a, Combattente b)`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore. (Le struct arrivano per copia: puoi modificarle.)', 'Combattente a = {"Ada", 20, 8}, b = {"Bob", 30, 5};\neq_str("duello", duello(a, b), "Ada");\neq_int("copie", a.vita, 20);\nCombattente c = {"Cid", 5, 1};\neq_str("duello 2", duello(c, b), "Bob");', ['`while (a.vita > 0 && b.vita > 0)`', 'b risponde solo se è ancora vivo.']),
   ('Scrivi `int sopravvissuti(const Combattente v[], int n)`: quanti hanno vita maggiore di 0.', 'Combattente v[] = {{"a", 0, 1}, {"b", 3, 1}, {"c", 9, 1}};\neq_int("vivi", sopravvissuti(v, 3), 2);', ['Un contatore.', '`v[i].vita > 0`']),
 ], prog('typedef struct {\n    const char *nome;\n    int vita;\n    int forza;\n} Combattente;\n\nvoid subisci(Combattente *c, int d) {\n    c->vita -= d;\n    if (c->vita < 0) c->vita = 0;\n}\n\nvoid colpisci(const Combattente *a, Combattente *b) {\n    subisci(b, a->forza);\n}\n\nconst char *duello(Combattente a, Combattente b) {\n    while (a.vita > 0 && b.vita > 0) {\n        colpisci(&a, &b);\n        if (b.vita > 0) colpisci(&b, &a);\n    }\n    return a.vita > 0 ? a.nome : b.nome;\n}\n\nint sopravvissuti(const Combattente v[], int n) {\n    int c = 0;\n    for (int i = 0; i < n; i++) if (v[i].vita > 0) c++;\n    return c;\n}', 'Combattente a = {"Ada", 20, 8}, b = {"Bob", 30, 5};\nprintf("%s\\n", duello(a, b));'),
   prog('// scrivi qui il tipo Combattente e le funzioni', 'printf("arena\\n");')))

# ------------------------------------------------------------ 9
sec('Memoria dinamica', 'malloc e free, array dinamici, realloc, stringhe dinamiche, liste collegate', [
 L('01-malloc', 'Chiedere memoria: malloc e free',
   """`malloc(byte)` (da `stdlib.h`) chiede al sistema un blocco di memoria e ne restituisce l'indirizzo (o `NULL` se non c'è spazio). Quando non serve più, va **restituita** con `free`, altrimenti si "perde" (*memory leak*).

```c
int *v = malloc(n * sizeof(int));
if (v == NULL) return;   // memoria finita
v[0] = 42;
free(v);
```""",
   'int *p = malloc(sizeof(int));\n*p = 7;\nprintf("%d\\n", *p);\nfree(p);',
   'Scrivi `int *quadrati(int n)`: crea con `malloc` un array di n interi con i quadrati 0, 1, 4, 9… e lo restituisce (sarà chi chiama a fare `free`).',
   prog('int *quadrati(int n) {\n    int *v = malloc(n * sizeof(int));\n    if (v == NULL) return NULL;\n    for (int i = 0; i < n; i++) v[i] = i * i;\n    return v;\n}', 'int *q = quadrati(4);\nprintf("%d\\n", q[3]);\nfree(q);', ('stdio.h', 'stdlib.h')),
   'int *q = quadrati(5);\ncheck("non NULL", q != NULL, "malloc ha restituito NULL");\nif (q) {\n    eq_int("q[0]", q[0], 0);\n    eq_int("q[4]", q[4], 16);\n    free(q);\n}',
   ['`malloc(n * sizeof(int))`', 'Riempi con un `for` e restituisci il puntatore.'], start=stub([('int *quadrati(int n)', 'NULL')], 'int *q = quadrati(4);\nif (q) printf("%d\\n", q[3]);\nfree(q);', ('stdio.h', 'stdlib.h'))),
 L('02-copia', 'Copiare in memoria nuova',
   """Spesso si crea una **copia** indipendente di un array. `memcpy(dest, src, byte)` (da `string.h`) copia un blocco di memoria:

```c
int *copia = malloc(n * sizeof(int));
memcpy(copia, originale, n * sizeof(int));
```""",
   'int a[] = {1, 2, 3};\nint b[3];\nmemcpy(b, a, sizeof a);\nprintf("%d\\n", b[2]);',
   'Scrivi `int *unisci(const int a[], int na, const int b[], int nb)`: un nuovo array con prima gli elementi di a e poi quelli di b.',
   prog('int *unisci(const int a[], int na, const int b[], int nb) {\n    int *r = malloc((na + nb) * sizeof(int));\n    if (r == NULL) return NULL;\n    memcpy(r, a, na * sizeof(int));\n    memcpy(r + na, b, nb * sizeof(int));\n    return r;\n}', 'int a[] = {1}, b[] = {2, 3};\nint *u = unisci(a, 1, b, 2);\nprintf("%d %d %d\\n", u[0], u[1], u[2]);\nfree(u);', ('stdio.h', 'stdlib.h', 'string.h')),
   'int a[] = {1, 2}, b[] = {7, 8, 9};\nint *u = unisci(a, 2, b, 3);\ncheck("non NULL", u != NULL, "malloc ha restituito NULL");\nif (u) {\n    eq_int("u[0]", u[0], 1);\n    eq_int("u[2]", u[2], 7);\n    eq_int("u[4]", u[4], 9);\n    free(u);\n}',
   ['La dimensione totale è `(na + nb) * sizeof(int)`.', 'La seconda copia parte da `r + na`.'], start=stub([('int *unisci(const int a[], int na, const int b[], int nb)', 'NULL')], 'int a[] = {1}, b[] = {2, 3};\nint *u = unisci(a, 1, b, 2);\nif (u) printf("%d\\n", u[0]);\nfree(u);', ('stdio.h', 'stdlib.h', 'string.h'))),
 L('03-realloc', 'Far crescere: realloc',
   """`realloc(p, nuovi_byte)` cambia la dimensione di un blocco (copiando i dati se deve spostarlo) e restituisce il nuovo indirizzo. Così si costruiscono array che **crescono**:

```c
typedef struct {
    int *dati;
    int n, cap;
} Lista;

if (l->n == l->cap) {
    l->cap = l->cap ? l->cap * 2 : 4;
    l->dati = realloc(l->dati, l->cap * sizeof(int));
}
l->dati[l->n++] = x;
```""",
   'int *v = malloc(2 * sizeof(int));\nv = realloc(v, 10 * sizeof(int));\nv[9] = 1;\nfree(v);',
   'Con il tipo `Lista` (inizialmente `{NULL, 0, 0}`), scrivi `void aggiungi(Lista *l, int x)` che raddoppia la capacità quando è piena (partendo da 4), e `void libera(Lista *l)`.',
   prog('typedef struct {\n    int *dati;\n    int n, cap;\n} Lista;\n\nvoid aggiungi(Lista *l, int x) {\n    if (l->n == l->cap) {\n        l->cap = l->cap ? l->cap * 2 : 4;\n        l->dati = realloc(l->dati, l->cap * sizeof(int));\n    }\n    l->dati[l->n++] = x;\n}\n\nvoid libera(Lista *l) {\n    free(l->dati);\n    l->dati = NULL;\n    l->n = l->cap = 0;\n}', 'Lista l = {NULL, 0, 0};\naggiungi(&l, 5);\nprintf("%d\\n", l.dati[0]);\nlibera(&l);', ('stdio.h', 'stdlib.h')),
   'Lista l = {NULL, 0, 0};\nfor (int i = 0; i < 100; i++) aggiungi(&l, i * 2);\neq_int("n", l.n, 100);\ncheck("capacità", l.cap >= 100, "la capacità deve bastare");\nif (l.n == 100) eq_int("ultimo", l.dati[99], 198);\nlibera(&l);\ncheck("liberata", l.dati == NULL && l.n == 0, "libera deve azzerare la lista");',
   ['Quando `l->n == l->cap`, nuova capacità e `realloc`.', '`realloc(NULL, ...)` funziona come `malloc`.'], start=stub([('void aggiungi(Lista *l, int x)', None), ('void libera(Lista *l)', None)], 'Lista l = {NULL, 0, 0};\naggiungi(&l, 5);\nlibera(&l);', ('stdio.h', 'stdlib.h'), extra='typedef struct {\n    int *dati;\n    int n, cap;\n} Lista;')),
 L('04-stringhe', 'Stringhe dinamiche',
   """Per creare una stringa nuova bisogna ricordarsi del posto per il `'\\0'`: `strlen(s) + 1` byte.

```c
char *copia(const char *s) {
    char *r = malloc(strlen(s) + 1);
    if (r) strcpy(r, s);
    return r;
}
```""",
   'char *s = malloc(6);\nstrcpy(s, "ciao!");\nprintf("%s\\n", s);\nfree(s);',
   'Scrivi `char *ripeti(const char *s, int volte)`: una nuova stringa con `s` ripetuta `volte` volte.',
   prog('char *ripeti(const char *s, int volte) {\n    size_t n = strlen(s);\n    char *r = malloc(n * volte + 1);\n    if (r == NULL) return NULL;\n    r[0] = \'\\0\';\n    for (int i = 0; i < volte; i++) strcat(r, s);\n    return r;\n}', 'char *r = ripeti("ah", 3);\nprintf("%s\\n", r);\nfree(r);', ('stdio.h', 'stdlib.h', 'string.h')),
   'char *r = ripeti("ah", 3);\neq_str("ahahah", r, "ahahah");\nfree(r);\nr = ripeti("x", 0);\neq_str("zero volte", r, "");\nfree(r);',
   ['Servono `strlen(s) * volte + 1` byte.', 'Parti da una stringa vuota (`r[0] = \'\\0\'`) e usa `strcat`.'], start=stub([('char *ripeti(const char *s, int volte)', 'NULL')], 'char *r = ripeti("ah", 3);\nif (r) printf("%s\\n", r);\nfree(r);', ('stdio.h', 'stdlib.h', 'string.h'))),
 L('05-lista', 'Liste collegate',
   """Una **lista collegata** è fatta di **nodi** allocati uno per uno: ognuno contiene un valore e il puntatore al nodo successivo (`NULL` per l'ultimo).

```c
typedef struct Nodo {
    int valore;
    struct Nodo *next;
} Nodo;

Nodo *in_testa(Nodo *testa, int v) {
    Nodo *n = malloc(sizeof(Nodo));
    n->valore = v;
    n->next = testa;
    return n;   // la nuova testa
}
```""",
   'for (Nodo *p = testa; p != NULL; p = p->next) {\n    printf("%d\\n", p->valore);\n}',
   'Con il tipo `Nodo`, scrivi `Nodo *in_testa(Nodo *testa, int v)`, `int somma(const Nodo *testa)` e `void libera(Nodo *testa)`.',
   prog('typedef struct Nodo {\n    int valore;\n    struct Nodo *next;\n} Nodo;\n\nNodo *in_testa(Nodo *testa, int v) {\n    Nodo *n = malloc(sizeof(Nodo));\n    n->valore = v;\n    n->next = testa;\n    return n;\n}\n\nint somma(const Nodo *testa) {\n    int s = 0;\n    for (const Nodo *p = testa; p != NULL; p = p->next) s += p->valore;\n    return s;\n}\n\nvoid libera(Nodo *testa) {\n    while (testa) {\n        Nodo *dopo = testa->next;\n        free(testa);\n        testa = dopo;\n    }\n}', 'Nodo *l = in_testa(NULL, 1);\nl = in_testa(l, 2);\nprintf("%d\\n", somma(l));\nlibera(l);', ('stdio.h', 'stdlib.h')),
   'Nodo *l = NULL;\nfor (int i = 1; i <= 4; i++) l = in_testa(l, i);\ncheck("testa", l != NULL && l->valore == 4, "l\'ultimo inserito è in testa");\neq_int("somma", somma(l), 10);\neq_int("vuota", somma(NULL), 0);\nlibera(l);',
   ['In `libera` salva `next` **prima** di fare `free`.', 'Si scorre con `p = p->next`.'], start=stub([('Nodo *in_testa(Nodo *testa, int v)', 'testa'), ('int somma(const Nodo *testa)', '-1'), ('void libera(Nodo *testa)', None)], 'Nodo *l = in_testa(NULL, 1);\nprintf("%d\\n", somma(l));\nlibera(l);', ('stdio.h', 'stdlib.h'), extra='typedef struct Nodo {\n    int valore;\n    struct Nodo *next;\n} Nodo;')),
], B('Boss: il magazzino infinito', 'Il magazzino cresce senza limiti.', [
   ('Con il tipo `Nodo` (già dato come nel livello precedente), scrivi `Nodo *in_coda(Nodo *testa, int v)`: aggiunge in **fondo** e restituisce la testa (che cambia solo se la lista era vuota).', 'Nodo *l = NULL;\nl = in_coda(l, 1);\nl = in_coda(l, 2);\nl = in_coda(l, 3);\ncheck("ordine", l && l->valore == 1 && l->next && l->next->valore == 2 && l->next->next && l->next->next->valore == 3, "attesa la lista 1 → 2 → 3");', ['Crea il nodo con `next = NULL`.', 'Se la lista è vuota è lui la testa, altrimenti scorri fino all\'ultimo.']),
   ('Scrivi `int lunghezza(const Nodo *t)` e `Nodo *togli(Nodo *t, int v)`: toglie (con `free`) il primo nodo con valore v e restituisce la testa.', 'Nodo *l = NULL;\nfor (int i = 1; i <= 4; i++) l = in_coda(l, i);\nl = togli(l, 1);\nl = togli(l, 3);\nl = togli(l, 9);\neq_int("lunghezza", lunghezza(l), 2);\ncheck("rimasti", l && l->valore == 2 && l->next && l->next->valore == 4, "attesa la lista 2 → 4");', ['Caso speciale: è la testa da togliere.', 'Altrimenti tieni il nodo precedente e ricollega `prec->next = nodo->next`.']),
   ('Scrivi `int *in_array(const Nodo *t, int *n)`: un array dinamico con i valori in ordine; la lunghezza va scritta in `*n`.', 'Nodo *l = NULL;\nfor (int i = 1; i <= 3; i++) l = in_coda(l, i * 10);\nint n = 0;\nint *a = in_array(l, &n);\neq_int("n", n, 3);\nif (a && n == 3) {\n    eq_int("primo", a[0], 10);\n    eq_int("ultimo", a[2], 30);\n}\nfree(a);', ['Prima conta con `lunghezza`.', 'Poi `malloc` e copia scorrendo la lista.']),
 ], prog('typedef struct Nodo {\n    int valore;\n    struct Nodo *next;\n} Nodo;\n\nNodo *in_coda(Nodo *testa, int v) {\n    Nodo *n = malloc(sizeof(Nodo));\n    n->valore = v;\n    n->next = NULL;\n    if (testa == NULL) return n;\n    Nodo *p = testa;\n    while (p->next) p = p->next;\n    p->next = n;\n    return testa;\n}\n\nint lunghezza(const Nodo *t) {\n    int n = 0;\n    for (; t; t = t->next) n++;\n    return n;\n}\n\nNodo *togli(Nodo *t, int v) {\n    if (t == NULL) return NULL;\n    if (t->valore == v) {\n        Nodo *dopo = t->next;\n        free(t);\n        return dopo;\n    }\n    for (Nodo *p = t; p->next; p = p->next) {\n        if (p->next->valore == v) {\n            Nodo *x = p->next;\n            p->next = x->next;\n            free(x);\n            break;\n        }\n    }\n    return t;\n}\n\nint *in_array(const Nodo *t, int *n) {\n    *n = lunghezza(t);\n    int *a = malloc((*n > 0 ? *n : 1) * sizeof(int));\n    for (int i = 0; t; t = t->next) a[i++] = t->valore;\n    return a;\n}', 'Nodo *l = in_coda(NULL, 1);\nprintf("%d\\n", lunghezza(l));', ('stdio.h', 'stdlib.h')),
   prog('typedef struct Nodo {\n    int valore;\n    struct Nodo *next;\n} Nodo;\n\n// scrivi qui le funzioni', 'printf("magazzino\\n");', ('stdio.h', 'stdlib.h'))))

# ------------------------------------------------------------ 10
sec('C da professionisti', 'enum, operatori sui bit, puntatori a funzione, qsort, macro', [
 L('01-enum', 'Costanti con nome: enum',
   """Un `enum` dà un nome a una serie di costanti intere (0, 1, 2… se non indicato):

```c
typedef enum { NORD, EST, SUD, OVEST } Direzione;

Direzione d = EST;    // vale 1
d = (d + 1) % 4;      // SUD
```""",
   'typedef enum { ROSSO, GIALLO, VERDE } Semaforo;\nSemaforo s = VERDE;\nprintf("%d\\n", s);',
   'Con il tipo `Direzione`, scrivi `Direzione gira_destra(Direzione d)` e `Direzione opposta(Direzione d)`.',
   prog('typedef enum { NORD, EST, SUD, OVEST } Direzione;\n\nDirezione gira_destra(Direzione d) {\n    return (d + 1) % 4;\n}\n\nDirezione opposta(Direzione d) {\n    return (d + 2) % 4;\n}', 'printf("%d\\n", gira_destra(OVEST));'),
   'eq_int("nord → est", gira_destra(NORD), EST);\neq_int("ovest → nord", gira_destra(OVEST), NORD);\neq_int("opposta di est", opposta(EST), OVEST);\neq_int("opposta di sud", opposta(SUD), NORD);',
   ['Le direzioni sono 0, 1, 2, 3 in senso orario.', 'Usa `% 4` per ricominciare.'], start=stub([('Direzione gira_destra(Direzione d)', 'd'), ('Direzione opposta(Direzione d)', 'd')], 'printf("%d\\n", gira_destra(OVEST));', extra='typedef enum { NORD, EST, SUD, OVEST } Direzione;')),
 L('02-bit', 'Operatori sui bit',
   """I numeri sono fatti di **bit**. Gli operatori sui bit lavorano su ognuno:

| | |
|---|---|
| `a & b` | AND: 1 dove entrambi sono 1 |
| `a \\| b` | OR: 1 dove almeno uno è 1 |
| `a ^ b` | XOR: 1 dove sono diversi |
| `1 << n` | il bit n acceso (2 alla n) |

Si usano per i **permessi** o le opzioni: ogni bit è un sì/no.

```c
#define LETTURA   (1 << 0)
#define SCRITTURA (1 << 1)
int p = LETTURA | SCRITTURA;
if (p & SCRITTURA) { ... }
p &= ~SCRITTURA;   // spegne il bit
```""",
   'printf("%d %d %d\\n", 6 & 3, 6 | 3, 1 << 4);',
   'Scrivi `int bit_accesi(unsigned int n)`: quanti bit valgono 1 (controlla `n & 1` e sposta con `n >>= 1`).',
   prog('int bit_accesi(unsigned int n) {\n    int c = 0;\n    while (n) {\n        c += n & 1;\n        n >>= 1;\n    }\n    return c;\n}', 'printf("%d\\n", bit_accesi(7));'),
   'eq_int("7 = 111", bit_accesi(7), 3);\neq_int("8 = 1000", bit_accesi(8), 1);\neq_int("0", bit_accesi(0), 0);\neq_int("255", bit_accesi(255), 8);',
   ['`n & 1` è l\'ultimo bit.', '`n >>= 1` lo butta via spostando tutto a destra.'], start=stub([('int bit_accesi(unsigned int n)', '-1')], 'printf("%d\\n", bit_accesi(7));')),
 L('03-puntatori-funzione', 'Puntatori a funzione',
   """Anche le funzioni hanno un indirizzo: un **puntatore a funzione** permette di passarle ad altre funzioni. La sintassi è un po' strana:

```c
int doppio(int x) { return x * 2; }

int (*f)(int) = doppio;   // f punta a una funzione int → int
f(5);                     // 10

void applica(int v[], int n, int (*f)(int)) {
    for (int i = 0; i < n; i++) v[i] = f(v[i]);
}
```""",
   'int quadrato(int x) { return x * x; }\n\nint (*op)(int) = quadrato;\nprintf("%d\\n", op(9));',
   'Scrivi `int conta_se(const int v[], int n, int (*prova)(int))`: quanti elementi rendono vera la funzione `prova`.',
   prog('int conta_se(const int v[], int n, int (*prova)(int)) {\n    int c = 0;\n    for (int i = 0; i < n; i++) {\n        if (prova(v[i])) c++;\n    }\n    return c;\n}\n\nint pari(int x) {\n    return x % 2 == 0;\n}', 'int v[] = {1, 2, 4};\nprintf("%d\\n", conta_se(v, 3, pari));'),
   'int v[] = {1, 2, 3, 4, 6};\neq_int("pari", conta_se(v, 5, pari), 3);\neq_int("nessuno", conta_se(v, 0, pari), 0);',
   ['Il parametro: `int (*prova)(int)`.', 'Si chiama come una funzione normale: `prova(v[i])`.'], start=stub([('int conta_se(const int v[], int n, int (*prova)(int))', '-1')], 'int v[] = {1, 2, 4};\nprintf("%d\\n", conta_se(v, 3, pari));', extra='int pari(int x) {\n    return x % 2 == 0;\n}')),
 L('04-qsort', 'Ordinare con qsort',
   """`qsort` (da `stdlib.h`) ordina qualsiasi array. Vuole una funzione di confronto che riceve due `const void *` (puntatori "generici") e restituisce un numero negativo, zero o positivo:

```c
int crescente(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}
qsort(v, n, sizeof(int), crescente);
```""",
   'int v[] = {3, 1, 2};\nqsort(v, 3, sizeof(int), crescente);',
   'Con il tipo `Giocatore`, scrivi la funzione di confronto `int per_punti(const void *a, const void *b)` (punti **decrescenti**; a parità, nome in ordine alfabetico con `strcmp`) e `void classifica(Giocatore v[], int n)` che usa `qsort`.',
   prog('typedef struct {\n    const char *nome;\n    int punti;\n} Giocatore;\n\nint per_punti(const void *a, const void *b) {\n    const Giocatore *x = a, *y = b;\n    if (x->punti != y->punti) return y->punti - x->punti;\n    return strcmp(x->nome, y->nome);\n}\n\nvoid classifica(Giocatore v[], int n) {\n    qsort(v, n, sizeof(Giocatore), per_punti);\n}', 'Giocatore g[] = {{"Bob", 5}, {"Ada", 9}};\nclassifica(g, 2);\nprintf("%s\\n", g[0].nome);', ('stdio.h', 'stdlib.h', 'string.h')),
   'Giocatore g[] = {{"Bob", 5}, {"Zoe", 9}, {"Ada", 9}, {"Cid", 1}};\nclassifica(g, 4);\neq_str("primo", g[0].nome, "Ada");\neq_str("secondo", g[1].nome, "Zoe");\neq_str("ultimo", g[3].nome, "Cid");',
   ['Converti i `const void *` in `const Giocatore *`.', 'Decrescente: `y->punti - x->punti`.'], start=stub([('int per_punti(const void *a, const void *b)', '0'), ('void classifica(Giocatore v[], int n)', None)], 'Giocatore g[] = {{"Bob", 5}, {"Ada", 9}};\nclassifica(g, 2);\nprintf("%s\\n", g[0].nome);', ('stdio.h', 'stdlib.h', 'string.h'), extra='typedef struct {\n    const char *nome;\n    int punti;\n} Giocatore;')),
 L('05-macro', 'Macro del preprocessore',
   """Prima della compilazione, il **preprocessore** sostituisce le macro. Una macro con parametri sembra una funzione, ma è solo testo sostituito: per questo i parametri vanno sempre **tra parentesi**!

```c
#define QUADRATO(x) ((x) * (x))
#define MIN(a, b) ((a) < (b) ? (a) : (b))

QUADRATO(1 + 2)   // ((1 + 2) * (1 + 2)) = 9
```

Senza parentesi, `x * x` con `1 + 2` darebbe `1 + 2 * 1 + 2` = 5!""",
   '#define DOPPIO(x) (2 * (x))\nprintf("%d\\n", DOPPIO(3 + 1));',
   'Definisci le macro `MAX(a, b)` e `LIMITA(x, lo, hi)` (x tenuto tra lo e hi, usando anche `MAX` e una `MIN` che scrivi tu).',
   prog('#define MAX(a, b) ((a) > (b) ? (a) : (b))\n#define MIN(a, b) ((a) < (b) ? (a) : (b))\n#define LIMITA(x, lo, hi) MIN(MAX((x), (lo)), (hi))', 'printf("%d\\n", LIMITA(15, 0, 10));'),
   'eq_int("max", MAX(3, 9), 9);\neq_int("max espressioni", MAX(1 + 1, 2 * 0), 2);\neq_int("sopra", LIMITA(15, 0, 10), 10);\neq_int("sotto", LIMITA(-4, 0, 10), 0);\neq_int("dentro", LIMITA(2 + 3, 0, 10), 5);',
   ['`#define MAX(a, b) ((a) > (b) ? (a) : (b))`', '`LIMITA` = il minimo tra `MAX(x, lo)` e `hi`.'], start=prog('// scrivi qui le macro MAX, MIN e LIMITA', 'printf("macro\\n");')),
], B('Boss: il computer di bordo', 'L\'ultimo boss di C controlla l\'astronave, bit per bit.', [
   ('Definisci `typedef enum { MOTORE = 1, SCUDI = 2, RADAR = 4, LUCI = 8 } Sistema;` e scrivi `int accendi(int stato, Sistema s)`, `int spegni(int stato, Sistema s)` e `int attivo(int stato, Sistema s)`.', 'int st = 0;\nst = accendi(st, MOTORE);\nst = accendi(st, RADAR);\neq_int("stato", st, 5);\ncheck("radar", attivo(st, RADAR), "il radar è acceso");\nst = spegni(st, MOTORE);\neq_int("spento", st, 4);\ncheck("scudi spenti", !attivo(st, SCUDI), "gli scudi sono spenti");', ['`stato | s` accende.', '`stato & ~s` spegne; `(stato & s) != 0` controlla.']),
   ('Scrivi `int esegui(int stato, int (*comandi[])(int, Sistema), const Sistema bersagli[], int n)`: applica in ordine n comandi, ognuno al suo sistema, e restituisce lo stato finale.', 'int (*cmd[])(int, Sistema) = {accendi, accendi, spegni};\nSistema b[] = {SCUDI, LUCI, SCUDI};\neq_int("sequenza", esegui(0, cmd, b, 3), 8);', ['`stato = comandi[i](stato, bersagli[i]);`', 'Un array di puntatori a funzione si usa come un array normale.']),
   ('Scrivi `int conta_attivi(int stato)`: quanti dei 4 sistemi sono accesi.', 'eq_int("tutti", conta_attivi(15), 4);\neq_int("due", conta_attivi(MOTORE | LUCI), 2);\neq_int("nessuno", conta_attivi(0), 0);', ['Conta i bit accesi.', 'Oppure prova i 4 sistemi con `attivo`.']),
 ], prog('typedef enum { MOTORE = 1, SCUDI = 2, RADAR = 4, LUCI = 8 } Sistema;\n\nint accendi(int stato, Sistema s) {\n    return stato | s;\n}\n\nint spegni(int stato, Sistema s) {\n    return stato & ~s;\n}\n\nint attivo(int stato, Sistema s) {\n    return (stato & s) != 0;\n}\n\nint esegui(int stato, int (*comandi[])(int, Sistema), const Sistema bersagli[], int n) {\n    for (int i = 0; i < n; i++) stato = comandi[i](stato, bersagli[i]);\n    return stato;\n}\n\nint conta_attivi(int stato) {\n    int c = 0;\n    for (int b = 1; b <= 8; b <<= 1) c += attivo(stato, b);\n    return c;\n}', 'printf("%d\\n", conta_attivi(MOTORE | LUCI));'),
   prog('// scrivi qui il tipo Sistema e le funzioni', 'printf("computer di bordo\\n");')))
