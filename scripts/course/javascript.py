# Corso di JavaScript: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'javascript'
COMMENT = '// scrivi qui'
S = []


def L(id, title, expl, ex, task, sol, tests, hints, **kw):
    return dict(id=id, title=title, expl=expl, ex=ex, task=task, sol=sol, tests=tests, hints=hints, **kw)


def P(id, title, expl, ex, code, hints):
    return dict(id=id, title=title, type='predict', expl=expl, ex=ex, code=code, hints=hints)


def sec(title, desc, levels, boss):
    S.append(dict(title=title, desc=desc, levels=levels, boss=boss))


def B(title, expl, phases, sol):
    return dict(title=title, expl=expl, phases=[dict(task=t, tests=x, hints=h) for t, x, h in phases], sol=sol)


# ------------------------------------------------------------ 1
sec('Primi passi', 'console.log, numeri e testo, let, const, operatori, template string', [
 L('01-console', 'Stampare con console.log',
   """`console.log(...)` mostra un messaggio. Il **testo** (stringa) va tra virgolette e ogni istruzione finisce con il punto e virgola:

```javascript
console.log("Ciao!");
```

Ogni `console.log` va a capo da solo.""",
   'console.log("Benvenuto in PixelCode");',
   'Stampa esattamente la riga `Ciao, mondo!`',
   'console.log("Ciao, mondo!");',
   'check("stampa Ciao, mondo!", OUTPUT.trim() === "Ciao, mondo!", "atteso: Ciao, mondo!");',
   ['Il testo va tra virgolette dentro le parentesi.', '`console.log("Ciao, mondo!");`']),
 L('02-numeri', 'Testo e numeri',
   """I **numeri** si scrivono senza virgolette e si possono calcolare; il testo tra virgolette resta testo:

```javascript
console.log(7 + 3);     // 10
console.log("7 + 3");   // 7 + 3
```

`console.log` accetta più valori separati da virgole e li stampa con uno spazio in mezzo.""",
   'console.log("Punti:", 40 + 2);',
   'Stampa su una riga il testo `Risultato:` seguito dal **calcolo** di `12 * 8` (deve uscire `Risultato: 96`).',
   'console.log("Risultato:", 12 * 8);',
   'check("stampa Risultato: 96", OUTPUT.trim() === "Risultato: 96", "atteso: Risultato: 96");',
   ['Due valori per `console.log`: il testo e il calcolo.', '`console.log("Risultato:", 12 * 8);`']),
 L('03-let', 'Variabili con let',
   """Una **variabile** conserva un valore con un nome. Si crea con `let` e può cambiare:

```javascript
let vite = 3;
vite = vite - 1;   // ora 2
vite += 5;         // ora 7
```""",
   'let oro = 50;\noro += 10;\nconsole.log(oro);',
   'Crea `let monete = 20`, poi **aggiungi 15** e infine **raddoppia** il valore, aggiornando sempre la stessa variabile.',
   'let monete = 20;\nmonete += 15;\nmonete *= 2;',
   'eq("monete finali", monete, 70);',
   ['`monete += 15` e poi `monete *= 2`.', 'Alla fine deve valere 70.']),
 L('04-const', 'Costanti con const',
   """`const` crea una variabile che **non può essere riassegnata**. Usala per i valori che non cambiano: è la scelta predefinita in JavaScript moderno.

```javascript
const nome = "Ada";
const anni = 36;
// nome = "Bob";  ← errore!
```""",
   'const PI = 3.14;\nconst raggio = 2;\nconsole.log(PI * raggio * raggio);',
   'Crea le costanti `eroe` con valore `"Luna"` e `livello` con valore `4`, e la costante `prossimo` uguale a `livello + 1`.',
   'const eroe = "Luna";\nconst livello = 4;\nconst prossimo = livello + 1;',
   'eq("eroe", eroe, "Luna");\neq("livello", livello, 4);\neq("prossimo", prossimo, 5);',
   ['Una `const` per riga.', '`const prossimo = livello + 1;`']),
 L('05-operatori', 'Resto e potenza',
   """Oltre a `+ - * /`:

| Operatore | Significato | Esempio |
|---|---|---|
| `%` | resto | `17 % 5` → `2` |
| `**` | potenza | `2 ** 3` → `8` |
| `Math.floor(x)` | arrotonda in giù | `Math.floor(17 / 5)` → `3` |""",
   'console.log(17 % 5, Math.floor(17 / 5));',
   '`totale = 100` minuti: calcola le ore piene in `ore` (usa `Math.floor`) e i minuti avanzati in `minuti` (usa `%`).',
   'const totale = 100;\nconst ore = Math.floor(totale / 60);\nconst minuti = totale % 60;',
   'eq("ore", ore, 1);\neq("minuti", minuti, 40);',
   ['Un\'ora ha 60 minuti.', '`Math.floor(totale / 60)` e `totale % 60`.']),
 L('06-template', 'Valori nel testo: template string',
   """Per inserire valori dentro un testo si usano i **backtick** `` ` `` e `${...}`:

```javascript
const nome = "Ada";
const livello = 7;
console.log(`${nome} è al livello ${livello}`);
```

Dentro `${ }` puoi fare calcoli: `${livello + 1}`.""",
   'const oro = 30;\nconsole.log(`Hai ${oro} monete, il doppio è ${oro * 2}`);',
   'Con `eroe = "Luna"` e `livello = 4`, stampa esattamente `Luna è al livello 4, prossimo: 5` usando una template string.',
   'const eroe = "Luna";\nconst livello = 4;\nconsole.log(`${eroe} è al livello ${livello}, prossimo: ${livello + 1}`);',
   'check("frase giusta", OUTPUT.trim() === "Luna è al livello 4, prossimo: 5", "atteso: Luna è al livello 4, prossimo: 5");',
   ['Usa i backtick, non le virgolette.', 'Il livello successivo è `${livello + 1}`.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti della bottega. Scrivi tutto nello stesso editor, una fase dopo l\'altra.', [
   ('Crea le costanti `prezzo = 12` e `quantita = 5`, poi `totale` con il loro prodotto.', 'eq("totale", totale, 60);', ['`const totale = prezzo * quantita;`', 'Definisci le costanti prima di usarle.']),
   ('Il cliente paga `pagato = 100`. Calcola `resto`, poi quante monete da 20 (`monete20`, con `Math.floor`) e quanto avanza (`avanzo`, con `%`).', 'eq("resto", resto, 40);\neq("monete da 20", monete20, 2);\neq("avanzo", avanzo, 0);', ['`const resto = pagato - totale;`', '`Math.floor(resto / 20)` e `resto % 20`.']),
   ('Stampa lo scontrino esattamente così: `5 pozioni x 12 = 60, resto 40`, con una template string.', 'check("scontrino", OUTPUT.includes("5 pozioni x 12 = 60, resto 40"), "atteso: 5 pozioni x 12 = 60, resto 40");', ['`console.log(`${quantita} pozioni x ${prezzo} = ${totale}, resto ${resto}`);`', 'Controlla spazi e virgola.']),
 ], 'const prezzo = 12;\nconst quantita = 5;\nconst totale = prezzo * quantita;\nconst pagato = 100;\nconst resto = pagato - totale;\nconst monete20 = Math.floor(resto / 20);\nconst avanzo = resto % 20;\nconsole.log(`${quantita} pozioni x ${prezzo} = ${totale}, resto ${resto}`);'))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'confronti, if, else, else if, && || !, operatore ternario', [
 L('01-confronti', 'Vero o falso',
   """Un **confronto** produce `true` o `false`:

| | |
|---|---|
| `===` uguale | `!==` diverso |
| `<` `>` | minore, maggiore |
| `<=` `>=` | minore o uguale, maggiore o uguale |

Usa sempre `===` (tre uguali): confronta anche il tipo, quindi `5 === "5"` è `false`.""",
   'console.log(5 > 3, 2 === 3, 5 === "5");',
   'Con `const vite = 0`, crea la costante `sconfitto` che vale `true` se le vite sono uguali a 0 (usa un confronto).',
   'const vite = 0;\nconst sconfitto = vite === 0;',
   'eq("sconfitto", sconfitto, true);',
   ['Il confronto di uguaglianza è `===`.', '`const sconfitto = vite === 0;`']),
 L('02-if', 'Se... allora: if',
   """`if` esegue il blocco tra graffe **solo se** la condizione (tra tonde) è vera:

```javascript
if (oro >= 100) {
  console.log("Sei ricco!");
}
```""",
   'const vita = 5;\nif (vita < 10) {\n  console.log("Attento!");\n}',
   'Con `const punti = 120`, stampa `Livello superato!` **solo se** i punti sono almeno 100.',
   'const punti = 120;\nif (punti >= 100) {\n  console.log("Livello superato!");\n}',
   'check("stampa il messaggio", OUTPUT.includes("Livello superato!"));',
   ['La condizione è `punti >= 100`.', 'Condizione tra tonde, blocco tra graffe.']),
 L('03-else', 'Altrimenti: else',
   """`else` indica cosa fare se la condizione è falsa. Viene eseguito **uno solo** dei due blocchi.

```javascript
function parita(n) {
  if (n % 2 === 0) {
    return "pari";
  } else {
    return "dispari";
  }
}
```

(`function` e `return` li vedrai bene più avanti: per ora basta completare il corpo.)""",
   'const eta = 15;\nif (eta >= 18) {\n  console.log("maggiorenne");\n} else {\n  console.log("minorenne");\n}',
   'Completa `segno(n)`: restituisce `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.',
   'function segno(n) {\n  if (n > 0) {\n    return "positivo";\n  } else {\n    return "non positivo";\n  }\n}',
   'eq("5", segno(5), "positivo");\neq("-2", segno(-2), "non positivo");\neq("0", segno(0), "non positivo");',
   ['La condizione è `n > 0`.', 'Nei due blocchi usa `return "positivo";` e `return "non positivo";`.'],
   start='function segno(n) {\n  // scrivi qui\n}\n'),
 L('04-else-if', 'Più casi: else if',
   """`else if` aggiunge altri casi, controllati **in ordine**: vince il primo vero.

```javascript
if (voto >= 9) {
  giudizio = "ottimo";
} else if (voto >= 6) {
  giudizio = "sufficiente";
} else {
  giudizio = "insufficiente";
}
```""",
   'const temp = 18;\nif (temp > 25) {\n  console.log("caldo");\n} else if (temp > 15) {\n  console.log("mite");\n} else {\n  console.log("freddo");\n}',
   'Completa `rango(punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   'function rango(punti) {\n  if (punti >= 90) {\n    return "oro";\n  } else if (punti >= 70) {\n    return "argento";\n  } else if (punti >= 50) {\n    return "bronzo";\n  } else {\n    return "nessuno";\n  }\n}',
   'eq("95", rango(95), "oro");\neq("70", rango(70), "argento");\neq("55", rango(55), "bronzo");\neq("10", rango(10), "nessuno");',
   ['Parti dalla soglia più alta.', 'Un `if`, due `else if` e un `else`.'], start='function rango(punti) {\n  // scrivi qui\n}\n'),
 L('05-logici', 'Combinare condizioni: && || !',
   """- `a && b` (e): vero se **entrambe** sono vere
- `a || b` (o): vero se **almeno una** è vera
- `!a` (non): rovescia il valore

```javascript
if (oro >= 50 && livello >= 3) {
  console.log("Puoi comprare la spada");
}
```""",
   'const pioggia = false;\nconst ombrello = true;\nconsole.log(!pioggia || ombrello);',
   'Completa `puoEntrare(eta, biglietto)`: `true` se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   'function puoEntrare(eta, biglietto) {\n  return (eta >= 12 && biglietto) || eta >= 65;\n}',
   'eq("ragazzo con biglietto", puoEntrare(14, true), true);\neq("ragazzo senza", puoEntrare(14, false), false);\neq("bambino", puoEntrare(8, true), false);\neq("anziano", puoEntrare(70, false), true);',
   ['Due casi uniti da `||`; il primo è un `&&`.', '`return (eta >= 12 && biglietto) || eta >= 65;`'], start='function puoEntrare(eta, biglietto) {\n  // scrivi qui\n}\n'),
 L('06-ternario', 'Scegliere in una riga: ? :',
   """L'operatore **ternario** sceglie tra due valori: `condizione ? seVero : seFalso`.

```javascript
const stato = vite > 0 ? "vivo" : "sconfitto";
```

È comodo per scelte semplici; per casi complessi meglio `if`.""",
   'const n = 7;\nconsole.log(n % 2 === 0 ? "pari" : "dispari");',
   'Completa `etichetta(n)` con un ternario: restituisce `"uno"` se n è 1, altrimenti `"molti"`.',
   'function etichetta(n) {\n  return n === 1 ? "uno" : "molti";\n}',
   'eq("1", etichetta(1), "uno");\neq("3", etichetta(3), "molti");',
   ['`condizione ? valore1 : valore2`', '`return n === 1 ? "uno" : "molti";`'], start='function etichetta(n) {\n  // scrivi qui\n}\n'),
 P('07-prevedi', 'Leggere le condizioni',
   'Segui le condizioni dall\'alto: con `if / else if / else` viene eseguito **un solo** ramo.',
   'const x = 3;\nif (x > 2) {\n  console.log("grande");\n}',
   'const livello = 8;\nconst oro = 40;\nif (livello > 10) {\n  console.log("veterano");\n} else if (livello > 5 && oro > 50) {\n  console.log("ricco");\n} else if (livello > 5) {\n  console.log("esperto");\n} else {\n  console.log("novizio");\n}\nconsole.log(oro > 100 ? "spendi" : "risparmia");',
   ['Il primo `if` è falso; nel secondo ramo serve anche `oro > 50`.', 'L\'ultima riga è indipendente.']),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le sue regole.', [
   ('Scrivi `pedaggio(eta)`: 0 sotto i 10 anni, 5 dai 10 ai 64, 2 dai 65 in su.', 'eq("bambino", pedaggio(6), 0);\neq("adulto", pedaggio(30), 5);\neq("10 anni", pedaggio(10), 5);\neq("anziano", pedaggio(70), 2);', ['`if (eta < 10) return 0;`', 'Poi `else if (eta < 65) return 5;` e infine `return 2;`.']),
   ('Scrivi `puoPassare(eta, monete)`: vero se le monete bastano a pagare il pedaggio.', 'eq("bastano", puoPassare(30, 5), true);\neq("non bastano", puoPassare(30, 4), false);\neq("gratis", puoPassare(5, 0), true);', ['Usa `pedaggio(eta)`.', '`return monete >= pedaggio(eta);`']),
   ('Scrivi `messaggio(eta, monete)`: `"Passa pure"` se può passare, altrimenti `"Ti mancano N monete"`.', 'eq("passa", messaggio(30, 9), "Passa pure");\neq("mancano", messaggio(30, 2), "Ti mancano 3 monete");', ['Usa `puoPassare`.', 'Una template string: `` `Ti mancano ${pedaggio(eta) - monete} monete` ``.']),
 ], 'function pedaggio(eta) {\n  if (eta < 10) return 0;\n  else if (eta < 65) return 5;\n  return 2;\n}\n\nfunction puoPassare(eta, monete) {\n  return monete >= pedaggio(eta);\n}\n\nfunction messaggio(eta, monete) {\n  return puoPassare(eta, monete) ? "Passa pure" : `Ti mancano ${pedaggio(eta) - monete} monete`;\n}'))

# ------------------------------------------------------------ 3
sec('Ripetere con i cicli', 'for, accumulatori, while, break e continue, for...of, cicli annidati', [
 L('01-for', 'Ripetere N volte: for',
   """Il ciclo `for` ha tre parti: **inizio**, **condizione** per continuare, **passo**:

```javascript
for (let i = 0; i < 3; i++) {
  console.log("giro", i);   // giro 0, giro 1, giro 2
}
```

`i++` significa `i = i + 1`.""",
   'for (let i = 1; i <= 3; i++) {\n  console.log("*".repeat(i));\n}',
   'Stampa i numeri da 0 a 4, uno per riga, con un ciclo `for`.',
   'for (let i = 0; i < 5; i++) {\n  console.log(i);\n}',
   'eq("da 0 a 4", OUTPUT.trim().split("\\n"), ["0", "1", "2", "3", "4"]);',
   ['Parti da `let i = 0` e continua finché `i < 5`.', 'Nel blocco `console.log(i);`.']),
 L('02-passo', 'Contare all\'indietro e a salti',
   """Il passo del `for` può essere qualsiasi cosa: `i += 2` per saltare, `i--` per scendere.

```javascript
for (let i = 10; i > 0; i -= 3) {
  console.log(i);   // 10 7 4 1
}
```""",
   'for (let n = 0; n <= 30; n += 10) {\n  console.log(n);\n}',
   'Stampa il conto alla rovescia `10 8 6 4 2`, un numero per riga.',
   'for (let n = 10; n > 0; n -= 2) {\n  console.log(n);\n}',
   'eq("10 8 6 4 2", OUTPUT.trim().split("\\n"), ["10", "8", "6", "4", "2"]);',
   ['Parti da 10 e scendi di 2.', '`for (let n = 10; n > 0; n -= 2)`']),
 L('03-accumulatore', 'Sommare in un ciclo',
   """Un **accumulatore** è una variabile che parte da 0 e cresce a ogni giro:

```javascript
let totale = 0;
for (let n = 1; n <= 3; n++) {
  totale += n;
}
console.log(totale);   // 6
```""",
   'let prodotto = 1;\nfor (let n = 1; n <= 4; n++) {\n  prodotto *= n;\n}\nconsole.log(prodotto);',
   'Completa `sommaFino(n)`: la somma dei numeri da 1 a n compreso, con un ciclo.',
   'function sommaFino(n) {\n  let totale = 0;\n  for (let i = 1; i <= n; i++) {\n    totale += i;\n  }\n  return totale;\n}',
   'eq("fino a 4", sommaFino(4), 10);\neq("fino a 100", sommaFino(100), 5050);\neq("fino a 0", sommaFino(0), 0);',
   ['Parti da `let totale = 0;`.', 'Il ciclo va da 1 a n compreso (`i <= n`), poi `return totale;`.'], start='function sommaFino(n) {\n  // scrivi qui\n}\n'),
 L('04-while', 'Finché è vero: while',
   """`while (condizione)` ripete il blocco **finché** la condizione è vera. Qualcosa nel blocco deve farla diventare falsa!

```javascript
let vite = 3;
while (vite > 0) {
  vite--;
}
```""",
   'let n = 1;\nwhile (n < 100) {\n  n *= 2;\n}\nconsole.log(n);',
   'Completa `anniPerRaddoppio(soldi)`: ogni anno i soldi crescono del 10% (`soldi *= 1.1`). Restituisci quanti anni servono per arrivare **almeno al doppio** della cifra iniziale.',
   'function anniPerRaddoppio(soldi) {\n  const obiettivo = soldi * 2;\n  let anni = 0;\n  while (soldi < obiettivo) {\n    soldi *= 1.1;\n    anni++;\n  }\n  return anni;\n}',
   'eq("da 100", anniPerRaddoppio(100), 8);\neq("da 1", anniPerRaddoppio(1), 8);',
   ['Salva prima l\'obiettivo: `const obiettivo = soldi * 2;`.', 'Nel `while` fai crescere i soldi e conta gli anni.'], start='function anniPerRaddoppio(soldi) {\n  // scrivi qui\n}\n'),
 L('05-break', 'Uscire o saltare: break e continue',
   """- `break` **esce** subito dal ciclo
- `continue` **salta** al giro successivo

```javascript
for (let n = 0; n < 10; n++) {
  if (n === 5) break;
  if (n % 2 === 0) continue;
  console.log(n);   // 1 3
}
```""",
   'for (let n = 1; n < 100; n++) {\n  if (n * n > 50) {\n    console.log(n);\n    break;\n  }\n}',
   'Completa `primoMultiplo(numeri, k)`: il primo numero dell\'array multiplo di `k`, oppure `null` se non c\'è. Fermati appena lo trovi. (Un array si scorre con `numeri[i]` e `numeri.length`.)',
   'function primoMultiplo(numeri, k) {\n  let trovato = null;\n  for (let i = 0; i < numeri.length; i++) {\n    if (numeri[i] % k === 0) {\n      trovato = numeri[i];\n      break;\n    }\n  }\n  return trovato;\n}',
   'eq("multiplo di 7", primoMultiplo([3, 14, 21], 7), 14);\neq("nessuno", primoMultiplo([1, 2, 4], 3), null);',
   ['Ciclo da 0 a `numeri.length - 1`.', 'Puoi anche fare `return numeri[i];` nel ciclo e `return null;` dopo.'], start='function primoMultiplo(numeri, k) {\n  // scrivi qui\n}\n'),
 L('06-for-of', 'Scorrere un array: for...of',
   """`for (const x of array)` passa per **ogni elemento**, senza bisogno di indici:

```javascript
const zaino = ["spada", "mappa"];
for (const oggetto of zaino) {
  console.log(oggetto);
}
```

Funziona anche sulle stringhe, carattere per carattere.""",
   'let lettere = 0;\nfor (const c of "pixel") {\n  lettere++;\n}\nconsole.log(lettere);',
   'Completa `contaVocali(testo)` con un `for...of`: quante vocali minuscole (a, e, i, o, u) contiene il testo.',
   'function contaVocali(testo) {\n  let n = 0;\n  for (const c of testo) {\n    if ("aeiou".includes(c)) n++;\n  }\n  return n;\n}',
   'eq("pixel", contaVocali("pixel"), 2);\neq("nessuna", contaVocali("brr"), 0);',
   ['`for (const c of testo)` scorre i caratteri.', '`"aeiou".includes(c)` dice se `c` è una vocale.'], start='function contaVocali(testo) {\n  // scrivi qui\n}\n'),
 L('07-annidati', 'Un ciclo dentro l\'altro',
   """Per ogni giro del ciclo esterno, quello interno fa **tutti** i suoi giri:

```javascript
for (let r = 0; r < 2; r++) {
  for (let c = 0; c < 3; c++) {
    console.log(r, c);
  }
}
```

Per aggiungere a un array: `risultati.push(valore)`.""",
   'for (let i = 1; i <= 2; i++) {\n  for (let j = 1; j <= 2; j++) {\n    console.log(i * j);\n  }\n}',
   'Completa `tabellina(n)`: un array con i prodotti `i * j` per `i` e `j` da 1 a n (prima tutti quelli con i = 1, poi i = 2…).',
   'function tabellina(n) {\n  const risultati = [];\n  for (let i = 1; i <= n; i++) {\n    for (let j = 1; j <= n; j++) {\n      risultati.push(i * j);\n    }\n  }\n  return risultati;\n}',
   'eq("n = 2", tabellina(2), [1, 2, 2, 4]);\neq("n = 3", tabellina(3).length, 9);',
   ['Parti da `const risultati = [];`.', 'Due `for` annidati con `risultati.push(i * j);`.'], start='function tabellina(n) {\n  // scrivi qui\n}\n'),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `pariFino(n)`: l\'array dei numeri pari da 2 a n compreso.', 'eq("fino a 10", pariFino(10), [2, 4, 6, 8, 10]);\neq("fino a 1", pariFino(1), []);', ['Un `for` che parte da 2 e sale di 2.', 'Aggiungi con `push`.']),
   ('Scrivi `scale(piani)`: quante scale servono se ognuna fa salire 3 piani (l\'ultima può salirne meno). Usa un `while`.', 'eq("10 piani", scale(10), 4);\neq("9 piani", scale(9), 3);\neq("0 piani", scale(0), 0);', ['Parti da `saliti = 0` e `n = 0`.', '`while (saliti < piani) { saliti += 3; n++; }`']),
   ('Scrivi `quadrato(n)`: una stringa di n righe con n `#`, separate da `\\n` (senza a capo finale).', 'eq("2", quadrato(2), "##\\n##");\neq("3", quadrato(3).split("#").length - 1, 9);', ['Raccogli le righe in un array: `"#".repeat(n)`.', '`righe.join("\\n")` le unisce.']),
 ], 'function pariFino(n) {\n  const r = [];\n  for (let i = 2; i <= n; i += 2) r.push(i);\n  return r;\n}\n\nfunction scale(piani) {\n  let saliti = 0;\n  let n = 0;\n  while (saliti < piani) {\n    saliti += 3;\n    n++;\n  }\n  return n;\n}\n\nfunction quadrato(n) {\n  const righe = [];\n  for (let i = 0; i < n; i++) righe.push("#".repeat(n));\n  return righe.join("\\n");\n}'))

# ------------------------------------------------------------ 4
sec('Funzioni', 'function, parametri, return, valori predefiniti, arrow function, funzioni come valori', [
 L('01-function', 'Definire una funzione',
   """Una **funzione** è un pezzo di codice con un nome, da usare quando serve. Si definisce con `function` e si chiama con le parentesi:

```javascript
function saluta() {
  console.log("Ciao!");
}

saluta();
saluta();
```""",
   'function urla() {\n  console.log("AAAH!");\n}\nurla();',
   'Definisci la funzione `fanfara()` che stampa `Ta-da!`, poi **chiamala due volte**.',
   'function fanfara() {\n  console.log("Ta-da!");\n}\nfanfara();\nfanfara();',
   'check("fanfara definita", typeof fanfara === "function");\ncheck("stampata due volte", OUTPUT.split("Ta-da!").length - 1 === 2, "Ta-da! deve comparire 2 volte");',
   ['`function fanfara() { ... }`', 'Poi scrivi `fanfara();` due volte.']),
 L('02-parametri', 'Parametri',
   """I **parametri** sono i valori passati alla funzione, tra le parentesi:

```javascript
function saluta(nome) {
  console.log(`Ciao ${nome}!`);
}
saluta("Ada");
```""",
   'function ripeti(parola, volte) {\n  console.log(parola.repeat(volte));\n}\nripeti("ah", 3);',
   'Definisci `presenta(nome, classe)` che stampa ad esempio `Sono Ada, la maga`, poi chiamala con `"Ada"` e `"maga"`.',
   'function presenta(nome, classe) {\n  console.log(`Sono ${nome}, la ${classe}`);\n}\npresenta("Ada", "maga");',
   'check("stampa giusta", OUTPUT.includes("Sono Ada, la maga"), "atteso: Sono Ada, la maga");\nconst righe = [];\nconst vecchio = console.log;\nconsole.log = (s) => righe.push(s);\npresenta("Bob", "spia");\nconsole.log = vecchio;\ncheck("usa i parametri", righe.includes("Sono Bob, la spia"), "con Bob e spia deve stampare: Sono Bob, la spia");',
   ['Due parametri: `function presenta(nome, classe)`.', 'Usa una template string.']),
 L('03-return', 'Restituire un valore: return',
   """`return` **restituisce** un valore a chi ha chiamato la funzione, che può usarlo nei calcoli. Dopo `return` la funzione termina.

```javascript
function doppio(n) {
  return n * 2;
}
const x = doppio(5) + 1;   // 11
```""",
   'function area(base, altezza) {\n  return base * altezza;\n}\nconsole.log(area(3, 4));',
   'Definisci `media(a, b)` che **restituisce** la media dei due numeri.',
   'function media(a, b) {\n  return (a + b) / 2;\n}',
   'eq("4 e 6", media(4, 6), 5);\neq("1 e 2", media(1, 2), 1.5);',
   ['Attento alle parentesi: prima la somma.', '`return (a + b) / 2;`']),
 L('04-default', 'Valori predefiniti',
   """Un parametro può avere un **valore predefinito**, usato se chi chiama non lo passa:

```javascript
function saluta(nome, saluto = "Ciao") {
  return `${saluto} ${nome}`;
}
saluta("Ada");          // "Ciao Ada"
saluta("Ada", "Ehi");   // "Ehi Ada"
```""",
   'function potenza(base, esp = 2) {\n  return base ** esp;\n}\nconsole.log(potenza(3), potenza(2, 5));',
   'Definisci `prezzoFinale(prezzo, sconto = 0)`: il prezzo scontato della percentuale `sconto` (20 = 20%).',
   'function prezzoFinale(prezzo, sconto = 0) {\n  return prezzo * (100 - sconto) / 100;\n}',
   'eq("senza sconto", prezzoFinale(50), 50);\neq("20%", prezzoFinale(50, 20), 40);',
   ['`sconto = 0` tra i parametri.', '`return prezzo * (100 - sconto) / 100;`']),
 L('05-arrow', 'Funzioni freccia',
   """Le **arrow function** sono un modo breve di scrivere funzioni:

```javascript
const doppio = (n) => n * 2;          // return implicito
const somma = (a, b) => {
  const s = a + b;
  return s;                           // con le graffe serve return
};
```""",
   'const quadrato = (x) => x * x;\nconsole.log(quadrato(9));',
   'Crea l\'arrow function `ipotenusa(a, b)` che restituisce `Math.sqrt(a * a + b * b)`, scritta in una sola riga.',
   'const ipotenusa = (a, b) => Math.sqrt(a * a + b * b);',
   'eq("3 e 4", ipotenusa(3, 4), 5);\neq("5 e 12", ipotenusa(5, 12), 13);',
   ['`const ipotenusa = (a, b) => ...;`', 'Senza graffe il valore viene restituito da solo.']),
 L('06-callback', 'Funzioni come valori',
   """In JavaScript una funzione è un **valore**: si può passare a un'altra funzione (si chiama *callback*).

```javascript
function applica(n, f) {
  return f(n);
}
applica(5, (x) => x + 1);   // 6
```""",
   'function dueVolte(f) {\n  f();\n  f();\n}\ndueVolte(() => console.log("eco"));',
   'Definisci `applicaATutti(numeri, f)`: restituisce un nuovo array con `f` applicata a ogni numero (usa un ciclo e `push`).',
   'function applicaATutti(numeri, f) {\n  const r = [];\n  for (const n of numeri) r.push(f(n));\n  return r;\n}',
   'eq("doppi", applicaATutti([1, 2, 3], (x) => x * 2), [2, 4, 6]);\neq("vuoto", applicaATutti([], (x) => x), []);',
   ['Scorri con `for (const n of numeri)`.', 'Aggiungi `f(n)` al nuovo array.']),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni.', [
   ('Scrivi `celsiusAFahrenheit(c)` (F = C × 9 / 5 + 32) come arrow function.', 'eq("0 gradi", celsiusAFahrenheit(0), 32);\neq("100 gradi", celsiusAFahrenheit(100), 212);', ['`const celsiusAFahrenheit = (c) => c * 9 / 5 + 32;`', 'Una sola riga.']),
   ('Scrivi `descrivi(c, unita = "C")`: `"20 C"`, oppure con `"F"` la temperatura convertita: `"68 F"`.', 'eq("celsius", descrivi(20), "20 C");\neq("fahrenheit", descrivi(20, "F"), "68 F");', ['Valore predefinito `unita = "C"`.', 'Se `unita === "F"` usa `celsiusAFahrenheit(c)`.']),
   ('Scrivi `converti(lista, f)`: applica la funzione `f` a ogni temperatura e restituisce il nuovo array.', 'eq("converte", converti([0, 100], celsiusAFahrenheit), [32, 212]);', ['Un ciclo con `push(f(t))`.', 'Oppure `lista.map(f)`.']),
 ], 'const celsiusAFahrenheit = (c) => c * 9 / 5 + 32;\n\nfunction descrivi(c, unita = "C") {\n  if (unita === "F") return `${celsiusAFahrenheit(c)} F`;\n  return `${c} C`;\n}\n\nfunction converti(lista, f) {\n  const r = [];\n  for (const t of lista) r.push(f(t));\n  return r;\n}'))

# ------------------------------------------------------------ 5
sec('Stringhe', 'lunghezza e indici, slice, maiuscole e spazi, split e join, cercare, sostituire', [
 L('01-indici', 'Lettere e posizioni',
   """Ogni carattere di una stringa ha una **posizione** che parte da 0:

```javascript
const parola = "pixel";
parola[0];                  // "p"
parola.length;              // 5
parola[parola.length - 1];  // "l" (l'ultimo)
parola.at(-1);              // "l" anche così
```""",
   'const nome = "Ada";\nconsole.log(nome[1], nome.length);',
   'Definisci `inizialeEFinale(parola)`: una stringa con la prima e l\'ultima lettera (`"drago"` → `"do"`).',
   'function inizialeEFinale(parola) {\n  return parola[0] + parola[parola.length - 1];\n}',
   'eq("drago", inizialeEFinale("drago"), "do");\neq("re", inizialeEFinale("re"), "re");',
   ['La prima è `parola[0]`.', 'L\'ultima è `parola[parola.length - 1]` (o `parola.at(-1)`).']),
 L('02-slice', 'Pezzi di stringa: slice',
   """`slice(inizio, fine)` prende un pezzo (la fine è esclusa); con un numero negativo conta dalla fine:

```javascript
const s = "programmare";
s.slice(0, 3);   // "pro"
s.slice(3);      // "grammare"
s.slice(-2);     // "re"
```""",
   'console.log("dragone".slice(0, 5));',
   'Definisci `codice(nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   'function codice(nome) {\n  return nome.slice(0, 3) + nome.slice(-2);\n}',
   'eq("Leonardo", codice("Leonardo"), "Leodo");\neq("Pixel", codice("Pixel"), "Pixel");',
   ['Le prime 3: `nome.slice(0, 3)`.', 'Le ultime 2: `nome.slice(-2)`.']),
 L('03-metodi', 'Maiuscole e spazi',
   """Alcuni metodi delle stringhe (restituiscono una **nuova** stringa):

```javascript
"  Ciao  ".trim();      // "Ciao"
"ciao".toUpperCase();   // "CIAO"
"CIAO".toLowerCase();   // "ciao"
```""",
   'console.log("  drago rosso ".trim().toUpperCase());',
   'Definisci `capitalizza(parola)`: toglie gli spazi ai lati e mette la prima lettera maiuscola e le altre minuscole (`"  pIXEL "` → `"Pixel"`).',
   'function capitalizza(parola) {\n  const p = parola.trim();\n  return p[0].toUpperCase() + p.slice(1).toLowerCase();\n}',
   'eq("pIXEL", capitalizza("  pIXEL "), "Pixel");\neq("ada", capitalizza("ada"), "Ada");',
   ['Prima `trim()`.', 'Poi `p[0].toUpperCase() + p.slice(1).toLowerCase()`.']),
 L('04-split-join', 'Spezzare e unire: split e join',
   """- `testo.split(" ")` spezza in un **array** usando il separatore
- `array.join("-")` fa il contrario

```javascript
"a b c".split(" ");        // ["a", "b", "c"]
["x", "y"].join(", ");     // "x, y"
```""",
   'const parole = "il gatto nero".split(" ");\nconsole.log(parole.length, parole.join("_"));',
   'Definisci `slug(titolo)`: tutto minuscolo e le parole unite da trattini (`"Il Drago Rosso"` → `"il-drago-rosso"`).',
   'function slug(titolo) {\n  return titolo.toLowerCase().split(" ").join("-");\n}',
   'eq("titolo", slug("Il Drago Rosso"), "il-drago-rosso");\neq("una parola", slug("Bit"), "bit");',
   ['Prima `toLowerCase()`, poi `split(" ")`.', 'Infine `join("-")`.']),
 L('05-cercare', 'Cercare nel testo',
   """- `testo.includes("ago")` → `true` se lo contiene
- `testo.indexOf("ago")` → la posizione, o `-1`
- `testo.startsWith("Ciao")`, `testo.endsWith("!")`""",
   'const frase = "banana";\nconsole.log(frase.includes("nan"), frase.indexOf("n"), frase.endsWith("a"));',
   'Definisci `eDomanda(frase)`: `true` se la frase (senza spazi ai lati) finisce con `?` e inizia con una delle parole `"Come"`, `"Dove"` o `"Chi"`.',
   'function eDomanda(frase) {\n  const f = frase.trim();\n  return f.endsWith("?") && (f.startsWith("Come") || f.startsWith("Dove") || f.startsWith("Chi"));\n}',
   'eq("domanda", eDomanda("Dove sei? "), true);\neq("senza ?", eDomanda("Come va"), false);\neq("altra parola", eDomanda("Perché?"), false);',
   ['`f.endsWith("?")`', 'Unisci le tre `startsWith` con `||`, e il tutto con `&&`.']),
 L('06-replace', 'Sostituire: replaceAll',
   """- `testo.replace(a, b)` sostituisce la **prima** occorrenza
- `testo.replaceAll(a, b)` le sostituisce **tutte**

```javascript
"ciao ciao".replaceAll("ciao", "hey");   // "hey hey"
```""",
   'console.log("1.000.000".replaceAll(".", ""));',
   'Definisci `censura(frase, parola)`: sostituisce ogni occorrenza della parola con tanti `*` quante sono le sue lettere.',
   'function censura(frase, parola) {\n  return frase.replaceAll(parola, "*".repeat(parola.length));\n}',
   'eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***");\neq("niente", censura("tutto ok", "bug"), "tutto ok");',
   ['`"*".repeat(parola.length)` crea gli asterischi.', '`frase.replaceAll(parola, ...)`']),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene: tre funzioni sulle stringhe.', [
   ('Scrivi `acronimo(frase)`: le iniziali maiuscole delle parole (`"portable network graphics"` → `"PNG"`).', 'eq("PNG", acronimo("portable network graphics"), "PNG");\neq("due", acronimo("ciao mondo"), "CM");', ['`frase.split(" ")` e la prima lettera di ogni parola.', 'Accumula le iniziali e poi `toUpperCase()`.']),
   ('Scrivi `palindroma(s)`: vera se la stringa, senza spazi e in minuscolo, si legge uguale al contrario.', 'eq("anna", palindroma("Anna"), true);\neq("frase", palindroma("I topi non avevano nipoti"), true);\neq("no", palindroma("pixel"), false);', ['`const p = s.replaceAll(" ", "").toLowerCase();`', 'Al contrario: `p.split("").reverse().join("")`.']),
   ('Scrivi `parolaPiuLunga(frase)`: la parola più lunga (a parità, la prima).', 'eq("lunga", parolaPiuLunga("il drago dormiva sereno"), "dormiva");\neq("parità", parolaPiuLunga("re su"), "re");', ['Scorri le parole tenendo la migliore.', 'Aggiorna solo se `p.length > migliore.length`.']),
 ], 'function acronimo(frase) {\n  let r = "";\n  for (const p of frase.split(" ")) r += p[0];\n  return r.toUpperCase();\n}\n\nfunction palindroma(s) {\n  const p = s.replaceAll(" ", "").toLowerCase();\n  return p === p.split("").reverse().join("");\n}\n\nfunction parolaPiuLunga(frase) {\n  let migliore = "";\n  for (const p of frase.split(" ")) {\n    if (p.length > migliore.length) migliore = p;\n  }\n  return migliore;\n}'))

# ------------------------------------------------------------ 6
sec('Array', 'creare, push e pop, modificare, sort, map, filter, reduce, find', [
 L('01-array', 'Creare un array',
   """Un **array** contiene più valori in ordine, tra parentesi quadre:

```javascript
const zaino = ["spada", "pozione", "mappa"];
zaino[0];              // "spada"
zaino.length;          // 3
zaino.at(-1);          // "mappa"
```""",
   'const numeri = [4, 8, 15];\nconsole.log(numeri[1], numeri.length);',
   'Crea l\'array `pianeti` con `"Mercurio"`, `"Venere"` e `"Terra"`, poi la costante `ultimo` con l\'ultimo elemento (usando un indice, non scrivendo il nome).',
   'const pianeti = ["Mercurio", "Venere", "Terra"];\nconst ultimo = pianeti[pianeti.length - 1];',
   'eq("pianeti", pianeti, ["Mercurio", "Venere", "Terra"]);\neq("ultimo", ultimo, "Terra");',
   ['Gli elementi tra `[ ]`, separati da virgole.', 'L\'ultimo è `pianeti[pianeti.length - 1]` o `pianeti.at(-1)`.']),
 L('02-push-pop', 'Aggiungere e togliere',
   """- `arr.push(x)` aggiunge in fondo
- `arr.pop()` toglie (e restituisce) l'ultimo
- `arr.unshift(x)` aggiunge all'inizio
- `arr.shift()` toglie il primo""",
   'const pila = [1, 2];\npila.push(3);\nconsole.log(pila.pop(), pila.length);',
   'Definisci `turno(coda, nuovo)`: aggiunge `nuovo` in fondo alla coda, toglie il **primo** elemento e lo restituisce.',
   'function turno(coda, nuovo) {\n  coda.push(nuovo);\n  return coda.shift();\n}',
   'const c = ["Ada", "Bob"];\neq("esce il primo", turno(c, "Cid"), "Ada");\neq("coda aggiornata", c, ["Bob", "Cid"]);',
   ['Prima `coda.push(nuovo)`.', 'Poi `return coda.shift();`.']),
 L('03-modificare', 'Modificare e cercare',
   """Si modifica un elemento assegnando a una posizione; `includes` dice se un valore c'è:

```javascript
const vite = [3, 3, 3];
vite[1] = 2;              // [3, 2, 3]
vite.includes(2);         // true
vite.indexOf(2);          // 1
```""",
   'const punti = [10, 20, 30];\npunti[0] += 5;\nconsole.log(punti[0], punti.includes(20));',
   'Definisci `colpisci(vite, i)`: toglie 1 alla vita in posizione `i` (senza scendere sotto 0) e restituisce l\'array.',
   'function colpisci(vite, i) {\n  if (vite[i] > 0) vite[i] -= 1;\n  return vite;\n}',
   'eq("colpo", colpisci([3, 3, 3], 1), [3, 2, 3]);\neq("già a zero", colpisci([0, 1], 0), [0, 1]);',
   ['`vite[i] -= 1` toglie una vita.', 'Prima controlla `if (vite[i] > 0)`.']),
 L('04-sort', 'Ordinare: sort',
   """`sort` ordina l'array **stesso**. Attenzione: senza argomenti ordina come testo (`[10, 9]` resta `[10, 9]`)! Per i numeri si passa una funzione di confronto:

```javascript
[10, 9, 1].sort((a, b) => a - b);   // [1, 9, 10]  crescente
[10, 9, 1].sort((a, b) => b - a);   // [10, 9, 1]  decrescente
```

Per non toccare l'originale: `[...arr].sort(...)` (una copia).""",
   'const n = [5, 20, 3];\nconsole.log([...n].sort((a, b) => a - b).join(" "));',
   'Definisci `podio(punteggi)`: i 3 punteggi più alti, dal più alto, **senza modificare** l\'array originale.',
   'function podio(punteggi) {\n  return [...punteggi].sort((a, b) => b - a).slice(0, 3);\n}',
   'const p = [40, 90, 10, 70, 85];\neq("podio", podio(p), [90, 85, 70]);\neq("originale intatto", p, [40, 90, 10, 70, 85]);',
   ['Copia con `[...punteggi]`, ordina con `(a, b) => b - a`.', 'Poi i primi 3 con `slice(0, 3)`.']),
 L('05-map', 'Trasformare: map',
   """`map` crea un **nuovo array** applicando una funzione a ogni elemento:

```javascript
[1, 2, 3].map((n) => n * 10);       // [10, 20, 30]
["a", "b"].map((s) => s.toUpperCase());
```""",
   'const prezzi = [10, 20];\nconsole.log(prezzi.map((p) => p * 2).join(" "));',
   'Definisci `lunghezze(parole)` con `map`: l\'array delle lunghezze delle parole.',
   'function lunghezze(parole) {\n  return parole.map((p) => p.length);\n}',
   'eq("lunghezze", lunghezze(["re", "drago", "elfo"]), [2, 5, 4]);',
   ['`parole.map((p) => ...)`', 'La lunghezza è `p.length`.']),
 L('06-filter', 'Selezionare: filter',
   """`filter` tiene solo gli elementi per cui la funzione restituisce `true`:

```javascript
[1, 2, 3, 4].filter((n) => n % 2 === 0);   // [2, 4]
```""",
   'const voti = [4, 7, 9];\nconsole.log(voti.filter((v) => v >= 6).length);',
   'Definisci `sopraMedia(numeri)`: i numeri maggiori della media, nell\'ordine originale. (Calcola prima la somma con un ciclo.)',
   'function sopraMedia(numeri) {\n  let somma = 0;\n  for (const n of numeri) somma += n;\n  const media = somma / numeri.length;\n  return numeri.filter((n) => n > media);\n}',
   'eq("sopra", sopraMedia([1, 5, 9, 3]), [5, 9]);',
   ['Calcola la media prima di filtrare.', '`numeri.filter((n) => n > media)`']),
 L('07-reduce', 'Riassumere: reduce',
   """`reduce` riduce un array a **un solo valore**, portandosi dietro un accumulatore:

```javascript
[1, 2, 3].reduce((somma, n) => somma + n, 0);   // 6
```

Il secondo argomento (`0`) è il valore iniziale dell'accumulatore.""",
   'const n = [2, 3, 4];\nconsole.log(n.reduce((p, x) => p * x, 1));',
   'Definisci `totaleCarrello(prezzi)` con `reduce`: la somma dei prezzi (0 se l\'array è vuoto).',
   'function totaleCarrello(prezzi) {\n  return prezzi.reduce((s, p) => s + p, 0);\n}',
   'eq("somma", totaleCarrello([5, 10, 2.5]), 17.5);\neq("vuoto", totaleCarrello([]), 0);',
   ['`prezzi.reduce((s, p) => s + p, 0)`', 'Il valore iniziale 0 serve anche per l\'array vuoto.']),
 L('08-find', 'Trovare: find e some',
   """- `find` restituisce il **primo** elemento che soddisfa la condizione (o `undefined`)
- `some` dice se **almeno uno** la soddisfa; `every` se **tutti**

```javascript
[3, 8, 12].find((n) => n > 5);    // 8
[3, 8].some((n) => n > 5);        // true
```""",
   'const eta = [12, 19, 30];\nconsole.log(eta.find((e) => e >= 18), eta.every((e) => e > 10));',
   'Definisci `primoCostoso(prezzi, soglia)`: il primo prezzo **maggiore** della soglia, usando `find`.',
   'function primoCostoso(prezzi, soglia) {\n  return prezzi.find((p) => p > soglia);\n}',
   'eq("trovato", primoCostoso([5, 50, 80], 20), 50);\neq("nessuno", primoCostoso([5], 20), undefined);',
   ['`prezzi.find((p) => p > soglia)`', 'Se non c\'è, `find` restituisce già `undefined`.']),
], B('Boss: il quartiermastro degli array', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Scrivi `aggiungiUnico(lista, oggetto)`: aggiunge l\'oggetto solo se non c\'è già e restituisce la lista.', 'eq("aggiunto", aggiungiUnico(["a"], "b"), ["a", "b"]);\neq("doppione", aggiungiUnico(["a"], "a"), ["a"]);', ['`if (!lista.includes(oggetto))`', 'Poi `push` e `return lista;`.']),
   ('Scrivi `nomiCostosi(oggetti, soglia)`: riceve oggetti `{ nome, prezzo }` e restituisce i **nomi** di quelli con prezzo almeno uguale alla soglia, in ordine alfabetico.', 'eq("costosi", nomiCostosi([{ nome: "spada", prezzo: 50 }, { nome: "arco", prezzo: 70 }, { nome: "mela", prezzo: 1 }], 50), ["arco", "spada"]);', ['`filter` poi `map((o) => o.nome)`.', 'Infine `sort()` (per le stringhe va bene senza argomenti).']),
   ('Scrivi `valoreTotale(oggetti)`: la somma dei prezzi con `reduce`.', 'eq("totale", valoreTotale([{ nome: "a", prezzo: 5 }, { nome: "b", prezzo: 7 }]), 12);\neq("vuoto", valoreTotale([]), 0);', ['`oggetti.reduce((s, o) => s + o.prezzo, 0)`', 'Non dimenticare il valore iniziale 0.']),
 ], 'function aggiungiUnico(lista, oggetto) {\n  if (!lista.includes(oggetto)) lista.push(oggetto);\n  return lista;\n}\n\nfunction nomiCostosi(oggetti, soglia) {\n  return oggetti.filter((o) => o.prezzo >= soglia).map((o) => o.nome).sort();\n}\n\nfunction valoreTotale(oggetti) {\n  return oggetti.reduce((s, o) => s + o.prezzo, 0);\n}'))

# ------------------------------------------------------------ 7
sec('Oggetti', 'oggetti, proprietà, Object.keys/entries, destrutturazione, spread, array di oggetti', [
 L('01-oggetti', 'Oggetti: chiave → valore',
   """Un **oggetto** raggruppa dati con un nome (proprietà), tra graffe:

```javascript
const eroe = { nome: "Ada", livello: 7 };
eroe.nome;          // "Ada"
eroe.oro = 50;      // aggiunge una proprietà
eroe.livello += 1;  // modifica
```""",
   'const capitali = { Italia: "Roma", Francia: "Parigi" };\nconsole.log(capitali.Francia);',
   'Crea l\'oggetto `drago` con `nome: "Fiamma"` e `vita: 100`, poi aggiungi la proprietà `elemento` con valore `"fuoco"` e togli 30 alla vita.',
   'const drago = { nome: "Fiamma", vita: 100 };\ndrago.elemento = "fuoco";\ndrago.vita -= 30;',
   'eq("drago", drago, { nome: "Fiamma", vita: 70, elemento: "fuoco" });',
   ['Crea l\'oggetto con le graffe.', 'Poi `drago.elemento = "fuoco";` e `drago.vita -= 30;`.']),
 L('02-parentesi', 'Proprietà con un nome variabile',
   """Se il nome della proprietà è in una variabile si usano le **quadre**. `in` dice se la proprietà esiste:

```javascript
const prezzi = { spada: 50 };
const cosa = "spada";
prezzi[cosa];          // 50
"arco" in prezzi;      // false
prezzi.arco ?? 0;      // 0  (?? = "se manca, usa...")
```""",
   'const listino = { mela: 1 };\nconst k = "mela";\nconsole.log(listino[k], "pera" in listino);',
   'Definisci `prezzo(listino, oggetto)`: il prezzo dall\'oggetto `listino`, oppure `-1` se manca.',
   'function prezzo(listino, oggetto) {\n  return oggetto in listino ? listino[oggetto] : -1;\n}',
   'eq("presente", prezzo({ spada: 50 }, "spada"), 50);\neq("assente", prezzo({ spada: 50 }, "arco"), -1);',
   ['`listino[oggetto]` legge la proprietà.', '`oggetto in listino ? ... : -1`']),
 L('03-entries', 'Scorrere un oggetto',
   """- `Object.keys(o)` → array delle chiavi
- `Object.values(o)` → array dei valori
- `Object.entries(o)` → array di coppie `[chiave, valore]`

```javascript
for (const [nome, voto] of Object.entries(voti)) { ... }
```""",
   'const voti = { Ada: 9, Bob: 6 };\nfor (const [nome, voto] of Object.entries(voti)) {\n  console.log(nome, voto);\n}',
   'Definisci `promossi(voti)`: i nomi (in ordine alfabetico) con voto **almeno 6**.',
   'function promossi(voti) {\n  return Object.entries(voti).filter(([n, v]) => v >= 6).map(([n]) => n).sort();\n}',
   'eq("promossi", promossi({ Zoe: 7, Bob: 5, Ada: 6 }), ["Ada", "Zoe"]);',
   ['Parti da `Object.entries(voti)`.', 'Filtra le coppie con voto ≥ 6, prendi i nomi e ordina.']),
 L('04-contare', 'Contare con un oggetto',
   """Un uso classico: contare quante volte compare ogni elemento.

```javascript
const conteggi = {};
for (const p of parole) {
  conteggi[p] = (conteggi[p] ?? 0) + 1;
}
```""",
   'const c = {};\nfor (const l of "mamma") c[l] = (c[l] ?? 0) + 1;\nconsole.log(c.m, c.a);',
   'Definisci `contaParole(frase)`: un oggetto con quante volte compare ogni parola (in minuscolo).',
   'function contaParole(frase) {\n  const c = {};\n  for (const p of frase.toLowerCase().split(" ")) {\n    c[p] = (c[p] ?? 0) + 1;\n  }\n  return c;\n}',
   'eq("conteggi", contaParole("Il gatto e il topo"), { il: 2, gatto: 1, e: 1, topo: 1 });',
   ['Parti da `const c = {};`.', '`c[p] = (c[p] ?? 0) + 1;`']),
 L('05-destrutturazione', 'Destrutturazione',
   """La **destrutturazione** estrae proprietà o elementi in variabili:

```javascript
const { nome, livello } = eroe;       // da un oggetto
const [primo, secondo] = classifica;  // da un array
function saluta({ nome }) { ... }     // anche nei parametri
```""",
   'const punto = { x: 3, y: 4 };\nconst { x, y } = punto;\nconsole.log(x + y);',
   'Definisci `distanza(p, q)` destrutturando i parametri `{ x, y }`: la distanza "a scacchiera" `|x1 - x2| + |y1 - y2|` (`Math.abs`).',
   'function distanza({ x: x1, y: y1 }, { x: x2, y: y2 }) {\n  return Math.abs(x1 - x2) + Math.abs(y1 - y2);\n}',
   'eq("distanza", distanza({ x: 1, y: 2 }, { x: 4, y: 6 }), 7);\neq("stesso punto", distanza({ x: 0, y: 0 }, { x: 0, y: 0 }), 0);',
   ['Puoi rinominare: `{ x: x1, y: y1 }`.', 'Oppure dentro la funzione: `const { x, y } = p;`.']),
 L('06-spread', 'Copiare e unire: spread',
   """I **tre puntini** `...` "spargono" un oggetto o un array dentro un altro: ottimo per fare **copie modificate** senza toccare l'originale.

```javascript
const base = { vita: 100, forza: 5 };
const boss = { ...base, vita: 500 };   // copia + modifica
const tutti = [...a, ...b];            // unisce due array
```""",
   'const a = [1, 2];\nconst b = [...a, 3];\nconsole.log(a.length, b.length);',
   'Definisci `potenzia(eroe)`: restituisce un **nuovo** oggetto uguale a `eroe` ma con `livello` aumentato di 1 (l\'originale non va modificato).',
   'function potenzia(eroe) {\n  return { ...eroe, livello: eroe.livello + 1 };\n}',
   'const e = { nome: "Ada", livello: 3 };\neq("nuovo", potenzia(e), { nome: "Ada", livello: 4 });\neq("originale intatto", e.livello, 3);',
   ['`{ ...eroe, livello: ... }`', 'Le proprietà scritte dopo lo spread sovrascrivono quelle copiate.']),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in oggetti.', [
   ('Scrivi `inventario(oggetti)`: da un array di nomi a un oggetto nome → quantità.', 'eq("inventario", inventario(["spada", "pozione", "pozione"]), { spada: 1, pozione: 2 });', ['Conta con `(inv[o] ?? 0) + 1`.', 'Parti da `{}`.']),
   ('Scrivi `piuFrequente(oggetti)`: l\'oggetto più presente (a parità, il primo in ordine alfabetico).', 'eq("frequente", piuFrequente(["b", "a", "b", "a", "c"]), "a");', ['Usa `inventario` e scorri `Object.keys(...).sort()`.', 'Aggiorna la migliore solo se la quantità è strettamente maggiore.']),
   ('Scrivi `aggiorna(scheda, modifiche)`: un **nuovo** oggetto con la scheda e le modifiche applicate sopra, senza toccare l\'originale.', 'const s = { nome: "Ada", vita: 10 };\neq("aggiornata", aggiorna(s, { vita: 5, oro: 1 }), { nome: "Ada", vita: 5, oro: 1 });\neq("originale", s.vita, 10);', ['Spread di entrambi.', '`{ ...scheda, ...modifiche }`']),
 ], 'function inventario(oggetti) {\n  const inv = {};\n  for (const o of oggetti) inv[o] = (inv[o] ?? 0) + 1;\n  return inv;\n}\n\nfunction piuFrequente(oggetti) {\n  const inv = inventario(oggetti);\n  let migliore = null;\n  for (const o of Object.keys(inv).sort()) {\n    if (migliore === null || inv[o] > inv[migliore]) migliore = o;\n  }\n  return migliore;\n}\n\nfunction aggiorna(scheda, modifiche) {\n  return { ...scheda, ...modifiche };\n}'))

# ------------------------------------------------------------ 8
sec('Classi', 'class e constructor, metodi, getter, extends, super, static', [
 L('01-class', 'Una classe e i suoi oggetti',
   """Una **classe** è uno stampo per creare oggetti con `new`. Il `constructor` prepara ogni nuovo oggetto; `this` è l'oggetto stesso:

```javascript
class Eroe {
  constructor(nome) {
    this.nome = nome;
    this.vita = 100;
  }
}
const ada = new Eroe("Ada");
```""",
   'class Punto {\n  constructor(x, y) {\n    this.x = x;\n    this.y = y;\n  }\n}\nconsole.log(new Punto(3, 4).x);',
   'Crea la classe `Pozione` con `constructor(nome, potenza)` che salva i due valori e la proprietà `usata` che parte da `false`.',
   'class Pozione {\n  constructor(nome, potenza) {\n    this.nome = nome;\n    this.potenza = potenza;\n    this.usata = false;\n  }\n}',
   'const p = new Pozione("cura", 20);\neq("nome", p.nome, "cura");\neq("potenza", p.potenza, 20);\neq("non usata", p.usata, false);',
   ['`constructor(nome, potenza) { ... }`', 'Salva con `this.nome = nome;` ecc.']),
 L('02-metodi', 'Metodi',
   """I **metodi** sono funzioni della classe che lavorano sui dati dell'oggetto con `this`:

```javascript
class Conto {
  constructor() { this.saldo = 0; }
  deposita(x) { this.saldo += x; }
}
```""",
   'class Contatore {\n  constructor() { this.n = 0; }\n  clic() { this.n++; }\n}\nconst c = new Contatore();\nc.clic();\nconsole.log(c.n);',
   'Crea la classe `Eroe` (`constructor(nome)`, vita 100) con il metodo `colpito(danno)` che toglie vita (minimo 0) e restituisce la vita rimasta.',
   'class Eroe {\n  constructor(nome) {\n    this.nome = nome;\n    this.vita = 100;\n  }\n\n  colpito(danno) {\n    this.vita = Math.max(0, this.vita - danno);\n    return this.vita;\n  }\n}',
   'const e = new Eroe("Ada");\neq("colpo", e.colpito(30), 70);\neq("minimo 0", e.colpito(500), 0);',
   ['Nel metodo usa `this.vita`.', '`this.vita = Math.max(0, this.vita - danno);`']),
 L('03-getter', 'Proprietà calcolate: get',
   """Un **getter** (`get`) è un metodo che si legge come una proprietà, senza parentesi:

```javascript
class Rettangolo {
  constructor(b, h) { this.b = b; this.h = h; }
  get area() { return this.b * this.h; }
}
new Rettangolo(2, 3).area;   // 6
```""",
   'class Cerchio {\n  constructor(r) { this.r = r; }\n  get diametro() { return this.r * 2; }\n}\nconsole.log(new Cerchio(5).diametro);',
   'Crea la classe `Mostro` con `nome` e `livello` e il getter `descrizione` che restituisce ad esempio `Slime (lv 3)`.',
   'class Mostro {\n  constructor(nome, livello) {\n    this.nome = nome;\n    this.livello = livello;\n  }\n\n  get descrizione() {\n    return `${this.nome} (lv ${this.livello})`;\n  }\n}',
   'eq("descrizione", new Mostro("Slime", 3).descrizione, "Slime (lv 3)");',
   ['`get descrizione() { return ...; }`', 'Una template string con `this.nome` e `this.livello`.']),
 L('04-extends', 'Ereditarietà: extends',
   """Con `extends` una classe **eredita** i metodi di un'altra e può ridefinirne alcuni:

```javascript
class Animale {
  verso() { return "..."; }
}
class Gatto extends Animale {
  verso() { return "miao"; }
}
```""",
   'class Veicolo {\n  ruote() { return 4; }\n}\nclass Bici extends Veicolo {\n  ruote() { return 2; }\n}\nconsole.log(new Bici().ruote());',
   'Data la classe `Arma` (già scritta), crea `Spada` che estende `Arma` con `danno()` che restituisce 10, e `Arco` con 6.',
   'class Arma {\n  danno() { return 1; }\n  descrivi() { return `danno ${this.danno()}`; }\n}\n\nclass Spada extends Arma {\n  danno() { return 10; }\n}\n\nclass Arco extends Arma {\n  danno() { return 6; }\n}',
   'eq("spada", new Spada().danno(), 10);\neq("arco", new Arco().descrivi(), "danno 6");\ncheck("Spada è un\'Arma", new Spada() instanceof Arma);',
   ['`class Spada extends Arma { danno() { return 10; } }`', '`descrivi` è ereditato.'],
   start='class Arma {\n  danno() { return 1; }\n  descrivi() { return `danno ${this.danno()}`; }\n}\n\n// scrivi qui Spada e Arco\n'),
 L('05-super', 'Riutilizzare il padre: super',
   """`super(...)` chiama il costruttore della classe madre (obbligatorio prima di usare `this`); `super.metodo()` chiama un suo metodo.

```javascript
class Mago extends Eroe {
  constructor(nome) {
    super(nome);      // nome e vita come un Eroe
    this.mana = 50;
  }
}
```""",
   'class A {\n  saluta() { return "ciao"; }\n}\nclass B extends A {\n  saluta() { return super.saluta() + "!"; }\n}\nconsole.log(new B().saluta());',
   'Data la classe `Eroe` (già scritta), crea `Mago extends Eroe` che con `super` riusa il costruttore e aggiunge `mana = 50`, più il metodo `incanta(costo)` che toglie mana e restituisce il mana rimasto.',
   'class Eroe {\n  constructor(nome) {\n    this.nome = nome;\n    this.vita = 100;\n  }\n}\n\nclass Mago extends Eroe {\n  constructor(nome) {\n    super(nome);\n    this.mana = 50;\n  }\n\n  incanta(costo) {\n    this.mana -= costo;\n    return this.mana;\n  }\n}',
   'const m = new Mago("Merlo");\neq("nome ereditato", m.nome, "Merlo");\neq("vita ereditata", m.vita, 100);\neq("incantesimo", m.incanta(20), 30);',
   ['`super(nome);` è la prima riga del costruttore.', 'Poi `this.mana = 50;`.'],
   start='class Eroe {\n  constructor(nome) {\n    this.nome = nome;\n    this.vita = 100;\n  }\n}\n\n// scrivi qui la classe Mago\n'),
 L('06-static', 'Metodi della classe: static',
   """Un metodo `static` appartiene alla **classe**, non ai singoli oggetti: si chiama con `NomeClasse.metodo()`. Spesso serve per creare oggetti in modo comodo.

```javascript
class Colore {
  constructor(r, g, b) { this.r = r; this.g = g; this.b = b; }
  static rosso() { return new Colore(255, 0, 0); }
}
Colore.rosso();
```""",
   'class Dado {\n  static facce() { return 6; }\n}\nconsole.log(Dado.facce());',
   'Crea la classe `Moneta` con `constructor(valore)` e il metodo statico `daCentesimi(c)` che crea una `Moneta` con valore `c / 100`.',
   'class Moneta {\n  constructor(valore) {\n    this.valore = valore;\n  }\n\n  static daCentesimi(c) {\n    return new Moneta(c / 100);\n  }\n}',
   'const m = Moneta.daCentesimi(250);\ncheck("è una Moneta", m instanceof Moneta);\neq("valore", m.valore, 2.5);',
   ['`static daCentesimi(c) { ... }`', 'Restituisce `new Moneta(c / 100)`.']),
], B('Boss: l\'arena degli oggetti', 'Nell\'arena combattono oggetti: costruisci le classi una fase alla volta.', [
   ('Crea `Combattente` con `nome`, `vita`, `forza` (dal costruttore), il metodo `vivo()`, `subisci(danno)` (vita minima 0) e `colpisci(altro)` che fa subire all\'altro la propria forza.', 'const a = new Combattente("A", 30, 10);\nconst b = new Combattente("B", 15, 4);\na.colpisci(b);\neq("colpo", b.vita, 5);\na.colpisci(b);\neq("minimo 0", b.vita, 0);\neq("sconfitto", b.vivo(), false);', ['`subisci(d) { this.vita = Math.max(0, this.vita - d); }`', '`colpisci(altro) { altro.subisci(this.forza); }`']),
   ('Crea `Golem extends Combattente` che subisce **metà** dei danni (arrotondata per difetto) usando `super.subisci`.', 'const g = new Golem("G", 40, 3);\nnew Combattente("X", 10, 10).colpisci(g);\neq("metà danno", g.vita, 35);', ['Ridefinisci `subisci(danno)` nel Golem.', '`super.subisci(Math.floor(danno / 2));`']),
   ('Aggiungi il getter `stato` (`"A: 30 PV"`) e la funzione `duello(a, b)`: colpiscono a turno (prima `a`) finché uno cade; restituisce il nome del vincitore.', 'eq("stato", new Combattente("A", 30, 1).stato, "A: 30 PV");\neq("duello", duello(new Combattente("Ada", 20, 8), new Combattente("Bob", 30, 5)), "Ada");', ['`while (a.vivo() && b.vivo())` con due colpi per giro.', 'Controlla `b.vivo()` prima che `b` risponda.']),
 ], 'class Combattente {\n  constructor(nome, vita, forza) {\n    this.nome = nome;\n    this.vita = vita;\n    this.forza = forza;\n  }\n\n  vivo() {\n    return this.vita > 0;\n  }\n\n  subisci(danno) {\n    this.vita = Math.max(0, this.vita - danno);\n  }\n\n  colpisci(altro) {\n    altro.subisci(this.forza);\n  }\n\n  get stato() {\n    return `${this.nome}: ${this.vita} PV`;\n  }\n}\n\nclass Golem extends Combattente {\n  subisci(danno) {\n    super.subisci(Math.floor(danno / 2));\n  }\n}\n\nfunction duello(a, b) {\n  while (a.vivo() && b.vivo()) {\n    a.colpisci(b);\n    if (b.vivo()) b.colpisci(a);\n  }\n  return a.vivo() ? a.nome : b.nome;\n}'))

# ------------------------------------------------------------ 9
sec('Errori e JSON', 'try/catch, throw, finally, errori personalizzati, JSON', [
 L('01-try', 'Gestire gli errori: try/catch',
   """Se un'operazione può fallire, mettila in un `try`: in caso di errore si salta al `catch` invece di fermare il programma.

```javascript
try {
  oggettoCheNonEsiste.metodo();
} catch (err) {
  console.log("Qualcosa è andato storto:", err.message);
}
```""",
   'try {\n  null.x;\n} catch (e) {\n  console.log("errore preso");\n}',
   'Definisci `leggiPrimo(lista)`: restituisce `lista[0].toUpperCase()`; se qualcosa va storto (lista vuota, elemento non stringa…) restituisce `"?"`.',
   'function leggiPrimo(lista) {\n  try {\n    return lista[0].toUpperCase();\n  } catch (e) {\n    return "?";\n  }\n}',
   'eq("ok", leggiPrimo(["ada"]), "ADA");\neq("vuota", leggiPrimo([]), "?");\neq("numero", leggiPrimo([5]), "?");',
   ['Metti il `return` dentro `try`.', 'Nel `catch` restituisci `"?"`.']),
 L('02-throw', 'Segnalare un errore: throw',
   """Anche tu puoi **lanciare** un errore quando i dati non vanno bene:

```javascript
function impostaEta(eta) {
  if (eta < 0) throw new Error("età negativa");
  return eta;
}
```""",
   'function radice(x) {\n  if (x < 0) throw new Error("negativo");\n  return Math.sqrt(x);\n}\ntry {\n  radice(-1);\n} catch (e) {\n  console.log(e.message);\n}',
   'Definisci `preleva(saldo, importo)`: il nuovo saldo; se l\'importo supera il saldo lancia un `Error` con messaggio `"saldo insufficiente"`.',
   'function preleva(saldo, importo) {\n  if (importo > saldo) throw new Error("saldo insufficiente");\n  return saldo - importo;\n}',
   'eq("prelievo", preleva(100, 30), 70);\nlet msg = null;\ntry {\n  preleva(10, 50);\n} catch (e) {\n  msg = e.message;\n}\neq("errore lanciato", msg, "saldo insufficiente");',
   ['`throw new Error("saldo insufficiente");`', 'Altrimenti `return saldo - importo;`.']),
 L('03-finally', 'Sempre e comunque: finally',
   """`finally` si esegue **sempre**, che ci sia stato un errore o no: serve per "rimettere a posto".

```javascript
try {
  rischioso();
} catch (e) {
  console.log("errore");
} finally {
  console.log("fine");
}
```""",
   'try {\n  console.log("provo");\n} finally {\n  console.log("fine");\n}',
   'Definisci `prova(f, registro)`: esegue `f()`; aggiunge a `registro` (array) `"ok"` se va bene o `"errore"` se lancia, e **in ogni caso** `"fine"`. Restituisce il risultato di `f()` o `null`.',
   'function prova(f, registro) {\n  let risultato = null;\n  try {\n    risultato = f();\n    registro.push("ok");\n  } catch (e) {\n    registro.push("errore");\n  } finally {\n    registro.push("fine");\n  }\n  return risultato;\n}',
   'const r = [];\neq("valido", prova(() => 5, r), 5);\neq("registro ok", r, ["ok", "fine"]);\nconst r2 = [];\neq("errore", prova(() => { throw new Error("x"); }, r2), null);\neq("registro errore", r2, ["errore", "fine"]);',
   ['`"ok"` dopo `f()` nel `try`, `"errore"` nel `catch`.', '`"fine"` nel `finally`.']),
 L('04-errore-classe', 'Errori personalizzati',
   """Puoi creare i tuoi tipi di errore estendendo `Error`, e riconoscerli con `instanceof`:

```javascript
class PozioneFinita extends Error {}

try {
  throw new PozioneFinita("borsa vuota");
} catch (e) {
  if (e instanceof PozioneFinita) console.log("compra pozioni!");
}
```""",
   'class TroppoCaldo extends Error {}\ntry {\n  throw new TroppoCaldo("40 gradi");\n} catch (e) {\n  console.log(e instanceof TroppoCaldo, e.message);\n}',
   'Crea l\'errore `ManaInsufficiente` e la funzione `lancia(mana, costo)`: restituisce il mana rimasto, oppure lancia `ManaInsufficiente` se il costo supera il mana.',
   'class ManaInsufficiente extends Error {}\n\nfunction lancia(mana, costo) {\n  if (costo > mana) throw new ManaInsufficiente("mana insufficiente");\n  return mana - costo;\n}',
   'eq("lancio", lancia(20, 5), 15);\nlet preso = false;\ntry {\n  lancia(3, 10);\n} catch (e) {\n  preso = e instanceof ManaInsufficiente;\n}\ncheck("lancia ManaInsufficiente", preso, "deve lanciare ManaInsufficiente");\ncheck("è un Error", new ManaInsufficiente("x") instanceof Error);',
   ['`class ManaInsufficiente extends Error {}`', 'Nella funzione `throw new ManaInsufficiente(...)`.']),
 L('05-json', 'Testo e dati: JSON',
   """**JSON** è il formato di testo per scambiare dati (salvataggi, server…):

```javascript
const testo = JSON.stringify({ nome: "Ada", lv: 3 });  // '{"nome":"Ada","lv":3}'
const dati = JSON.parse(testo);                         // di nuovo un oggetto
```

`JSON.parse` lancia un errore se il testo non è JSON valido.""",
   'const s = JSON.stringify([1, 2]);\nconsole.log(s, JSON.parse(s).length);',
   'Definisci `caricaSalvataggio(testo)`: restituisce l\'oggetto letto con `JSON.parse`; se il testo non è valido restituisce `{ livello: 1 }`.',
   'function caricaSalvataggio(testo) {\n  try {\n    return JSON.parse(testo);\n  } catch (e) {\n    return { livello: 1 };\n  }\n}',
   'eq("valido", caricaSalvataggio(\'{"livello":7}\'), { livello: 7 });\neq("rotto", caricaSalvataggio("{livello"), { livello: 1 });',
   ['`JSON.parse(testo)` dentro un `try`.', 'Nel `catch` restituisci `{ livello: 1 }`.']),
], B('Boss: il validatore di incantesimi', 'Il boss rifiuta ogni dato sbagliato.', [
   ('Crea l\'errore `IncantesimoNonValido` e la funzione `leggiPotenza(testo)`: converte con `Number(testo)`; se il risultato è `NaN` (usa `Number.isNaN`) lancia `IncantesimoNonValido`.', 'eq("numero", leggiPotenza("7"), 7);\nlet ok = false;\ntry { leggiPotenza("forte"); } catch (e) { ok = e instanceof IncantesimoNonValido; }\ncheck("non numero", ok, "deve lanciare IncantesimoNonValido");', ['`const n = Number(testo);`', '`if (Number.isNaN(n)) throw new IncantesimoNonValido("...");`']),
   ('Scrivi `controlla(potenza)`: lancia `IncantesimoNonValido` se la potenza non è tra 1 e 10, altrimenti la restituisce.', 'eq("valida", controlla(5), 5);\nlet ok2 = false;\ntry { controlla(11); } catch (e) { ok2 = e instanceof IncantesimoNonValido; }\ncheck("fuori intervallo", ok2, "11 non è valido");', ['`if (potenza < 1 || potenza > 10)`', 'Poi `throw`.']),
   ('Scrivi `validaTutti(json)`: riceve un testo JSON con un array di stringhe e restituisce le potenze valide, saltando quelle che lanciano `IncantesimoNonValido`.', 'eq("validi", validaTutti(\'["3", "x", "12", "10"]\'), [3, 10]);', ['`JSON.parse(json)` e poi un ciclo.', 'Per ogni elemento `try { r.push(controlla(leggiPotenza(t))); } catch (e) {}`.']),
 ], 'class IncantesimoNonValido extends Error {}\n\nfunction leggiPotenza(testo) {\n  const n = Number(testo);\n  if (Number.isNaN(n)) throw new IncantesimoNonValido("non è un numero");\n  return n;\n}\n\nfunction controlla(potenza) {\n  if (potenza < 1 || potenza > 10) throw new IncantesimoNonValido("fuori intervallo");\n  return potenza;\n}\n\nfunction validaTutti(json) {\n  const r = [];\n  for (const t of JSON.parse(json)) {\n    try {\n      r.push(controlla(leggiPotenza(t)));\n    } catch (e) {\n      if (!(e instanceof IncantesimoNonValido)) throw e;\n    }\n  }\n  return r;\n}'))

# ------------------------------------------------------------ 10
sec('JavaScript da esperti', 'closure, Map, Set, Promise, async/await, Promise.all', [
 L('01-closure', 'Closure: funzioni con memoria',
   """Una funzione creata dentro un'altra **ricorda** le variabili del posto in cui è nata, anche dopo: è una *closure*.

```javascript
function creaContatore() {
  let n = 0;
  return () => ++n;
}
const conta = creaContatore();
conta();   // 1
conta();   // 2
```""",
   'function moltiplicatore(k) {\n  return (x) => x * k;\n}\nconst triplo = moltiplicatore(3);\nconsole.log(triplo(5));',
   'Definisci `creaSalvadanaio()`: restituisce una funzione `versa(x)` che aggiunge `x` a un totale privato e restituisce il totale aggiornato. Ogni salvadanaio ha il suo totale.',
   'function creaSalvadanaio() {\n  let totale = 0;\n  return (x) => {\n    totale += x;\n    return totale;\n  };\n}',
   'const a = creaSalvadanaio();\nconst b = creaSalvadanaio();\na(5);\neq("a", a(10), 15);\neq("b separato", b(1), 1);',
   ['Una variabile `let totale = 0;` dentro `creaSalvadanaio`.', 'Restituisci una funzione che la aggiorna.']),
 L('02-map', 'Map: dizionari veri',
   """Una `Map` associa chiavi e valori come un oggetto, ma le chiavi possono essere di **qualsiasi tipo** e ha metodi comodi:

```javascript
const m = new Map();
m.set("spada", 50);
m.get("spada");     // 50
m.has("arco");      // false
m.size;             // 1
```""",
   'const m = new Map([["a", 1]]);\nm.set("b", 2);\nconsole.log(m.size, m.get("b"));',
   'Definisci `raggruppa(parole)`: una `Map` da lunghezza (numero) → array delle parole di quella lunghezza, nell\'ordine in cui compaiono.',
   'function raggruppa(parole) {\n  const m = new Map();\n  for (const p of parole) {\n    if (!m.has(p.length)) m.set(p.length, []);\n    m.get(p.length).push(p);\n  }\n  return m;\n}',
   'const g = raggruppa(["re", "elfo", "su", "orco"]);\neq("lunghezza 2", g.get(2), ["re", "su"]);\neq("lunghezza 4", g.get(4), ["elfo", "orco"]);\neq("gruppi", g.size, 2);',
   ['Se la chiave non c\'è: `m.set(p.length, [])`.', 'Poi `m.get(p.length).push(p)`.']),
 L('03-set', 'Set: niente doppioni',
   """Un `Set` contiene valori **senza ripetizioni**:

```javascript
const s = new Set([1, 1, 2]);   // {1, 2}
s.add(3);
s.has(2);                       // true
[...s];                         // di nuovo un array
```""",
   'const visti = new Set(["Roma", "Milano"]);\nvisti.add("Roma");\nconsole.log(visti.size);',
   'Definisci `inComune(a, b)`: l\'array **ordinato** (crescente) dei numeri presenti in entrambi gli array, senza doppioni.',
   'function inComune(a, b) {\n  const sb = new Set(b);\n  return [...new Set(a)].filter((x) => sb.has(x)).sort((x, y) => x - y);\n}',
   'eq("comuni", inComune([3, 1, 2, 2], [2, 3, 4]), [2, 3]);\neq("nessuno", inComune([1], [2]), []);',
   ['`new Set(a)` toglie i doppioni.', 'Filtra con `sb.has(x)` e ordina con `(x, y) => x - y`.']),
 L('04-promise', 'Promise: risultati che arriveranno',
   """Una **Promise** rappresenta un risultato **futuro** (un caricamento, un timer…). Si crea con `resolve` e si legge con `.then`:

```javascript
const attesa = new Promise((resolve) => {
  setTimeout(() => resolve("pronto!"), 10);
});
attesa.then((v) => console.log(v));
```""",
   'Promise.resolve(42).then((v) => console.log("valore:", v));',
   'Definisci `aspetta(ms, valore)`: restituisce una Promise che dopo `ms` millisecondi si risolve con `valore` (usa `setTimeout`).',
   'function aspetta(ms, valore) {\n  return new Promise((resolve) => {\n    setTimeout(() => resolve(valore), ms);\n  });\n}',
   'check("restituisce una Promise", aspetta(1, 0) instanceof Promise);\neq("valore", await aspetta(5, "ok"), "ok");',
   ['`return new Promise((resolve) => { ... });`', 'Dentro: `setTimeout(() => resolve(valore), ms);`']),
 L('05-async', 'async e await',
   """`async` rende una funzione asincrona; dentro, `await` **aspetta** una Promise come se fosse un valore normale:

```javascript
async function carica() {
  const dati = await scarica();
  return dati.length;
}
```

Gli errori di una Promise si gestiscono con il solito `try/catch`.""",
   'const dopo = (v) => new Promise((r) => setTimeout(() => r(v), 5));\nasync function main() {\n  const a = await dopo(2);\n  console.log(a * 10);\n}\nmain();',
   'Data `scarica(id)` (già scritta, restituisce una Promise), definisci `async function nomeUtente(id)` che restituisce il nome in maiuscolo; se `scarica` fallisce restituisce `"anonimo"`.',
   'const scarica = (id) => new Promise((ok, ko) => setTimeout(() => (id > 0 ? ok({ nome: "ada" }) : ko(new Error("non trovato"))), 5));\n\nasync function nomeUtente(id) {\n  try {\n    const u = await scarica(id);\n    return u.nome.toUpperCase();\n  } catch (e) {\n    return "anonimo";\n  }\n}',
   'eq("trovato", await nomeUtente(1), "ADA");\neq("errore", await nomeUtente(-1), "anonimo");',
   ['`const u = await scarica(id);` dentro un `try`.', 'Nel `catch` restituisci `"anonimo"`.'],
   start='const scarica = (id) => new Promise((ok, ko) => setTimeout(() => (id > 0 ? ok({ nome: "ada" }) : ko(new Error("non trovato"))), 5));\n\n// scrivi qui nomeUtente\n'),
 L('06-promise-all', 'Tutto insieme: Promise.all',
   """`Promise.all([p1, p2, ...])` aspetta **tutte** le Promise in parallelo e restituisce l'array dei risultati, nello stesso ordine:

```javascript
const [a, b] = await Promise.all([scarica(1), scarica(2)]);
```

È molto più veloce che aspettarle una dopo l'altra.""",
   'const dopo = (v, ms) => new Promise((r) => setTimeout(() => r(v), ms));\nPromise.all([dopo("a", 20), dopo("b", 5)]).then((r) => console.log(r.join("")));',
   'Data `prezzo(nome)` (già scritta, asincrona), definisci `async function totale(nomi)` che chiede tutti i prezzi **in parallelo** con `Promise.all` e restituisce la somma.',
   'const prezzo = (nome) => new Promise((r) => setTimeout(() => r(nome.length * 10), 5));\n\nasync function totale(nomi) {\n  const prezzi = await Promise.all(nomi.map(prezzo));\n  return prezzi.reduce((s, p) => s + p, 0);\n}',
   'eq("totale", await totale(["re", "spada"]), 70);\neq("vuoto", await totale([]), 0);',
   ['`nomi.map(prezzo)` crea un array di Promise.', '`await Promise.all(...)` e poi `reduce`.'],
   start='const prezzo = (nome) => new Promise((r) => setTimeout(() => r(nome.length * 10), 5));\n\n// scrivi qui totale\n'),
], B('Boss: il Re Spettro dei callback', 'L\'ultimo boss di JavaScript usa ogni strumento.', [
   ('Scrivi `creaCache(f)`: restituisce una funzione che chiama `f(x)` solo la prima volta per ogni `x` e poi riusa il risultato (usa una `Map` in una closure).', 'let chiamate = 0;\nconst lento = (x) => { chiamate++; return x * x; };\nconst veloce = creaCache(lento);\neq("risultato", veloce(4), 16);\nveloce(4);\neq("una sola chiamata", chiamate, 1);', ['Una `const memo = new Map();` dentro `creaCache`.', 'Se `memo.has(x)` restituisci `memo.get(x)`.']),
   ('Scrivi `unici(liste)`: riceve un array di array e restituisce tutti i valori distinti, ordinati come stringhe.', 'eq("unici", unici([["b", "a"], ["a", "c"]]), ["a", "b", "c"]);', ['`new Set(liste.flat())`', 'Poi `[...set].sort()`.']),
   ('Scrivi `async function soloRiuscite(lavori)`: riceve un array di funzioni che restituiscono Promise, le avvia tutte e restituisce l\'array dei risultati (in ordine) **solo di quelle riuscite**. Usa `Promise.allSettled`, che dà oggetti `{ status, value }`.', 'const ok = (v) => () => Promise.resolve(v);\nconst ko = () => () => Promise.reject(new Error("x"));\neq("riuscite", await soloRiuscite([ok(1), ko(), ok(3)]), [1, 3]);', ['`await Promise.allSettled(lavori.map((f) => f()))`', 'Filtra `status === "fulfilled"` e prendi `value`.']),
 ], 'function creaCache(f) {\n  const memo = new Map();\n  return (x) => {\n    if (!memo.has(x)) memo.set(x, f(x));\n    return memo.get(x);\n  };\n}\n\nfunction unici(liste) {\n  return [...new Set(liste.flat())].sort();\n}\n\nasync function soloRiuscite(lavori) {\n  const esiti = await Promise.allSettled(lavori.map((f) => f()));\n  return esiti.filter((e) => e.status === "fulfilled").map((e) => e.value);\n}'))
