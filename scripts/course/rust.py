# Corso di Rust: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'rust'
S = []


def stub(sigs, pre=''):
    return pre + '\n\n'.join(f'fn {s} {{\n    // scrivi qui\n' + (f'    {z}\n' if z else '') + '}' for s, z in sigs) + '\n'


COMMENT = 'fn main() {\n    // scrivi qui\n}'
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


def main(body):
    return 'fn main() {\n' + '\n'.join(('    ' + l) if l else '' for l in body.split('\n')) + '\n}\n'


HM = 'use std::collections::HashMap;\n\n'

# ------------------------------------------------------------ 1
sec('Primi passi', 'println!, let e mut, tipi e as, format!, const', [
 O('01-println', 'Il primo programma',
   """Un programma Rust parte dalla funzione `main`. Per stampare si usa la **macro** `println!` (il `!` indica una macro); `{}` è il posto dove va un valore:

```rust
fn main() {
    println!("Ciao!");
    println!("3 per 7 fa {}", 3 * 7);
}
```""",
   'fn main() {\n    println!("Benvenuto in PixelCode");\n}',
   'Stampa due righe: `Ciao, mondo!` e poi `Il risultato è 21` (calcola `3 * 7` nel codice con `{}`).',
   main('println!("Ciao, mondo!");\nprintln!("Il risultato è {}", 3 * 7);'),
   'Ciao, mondo!\nIl risultato è 21',
   ['`println!("Il risultato è {}", 3 * 7);`', 'Ogni istruzione finisce con `;`.']),
 O('02-mut', 'Variabili: let e mut',
   """In Rust le variabili create con `let` **non possono cambiare**. Per poterle modificare serve `mut`:

```rust
let nome = "Ada";
let mut vite = 3;
vite -= 1;
```

Dentro `{}` si può scrivere direttamente il nome di una variabile: `println!("{vite}")`.""",
   'let mut oro = 50;\noro += 10;\nprintln!("Oro: {oro}");',
   'Crea `monete` con 20, aggiungi 15, raddoppia e stampa `Monete: 70`.',
   main('let mut monete = 20;\nmonete += 15;\nmonete *= 2;\nprintln!("Monete: {monete}");'),
   'Monete: 70',
   ['Serve `let mut`, perché cambia.', '`println!("Monete: {monete}");`']),
 L('03-tipi', 'Tipi e conversioni: as',
   """I tipi principali: `i32` (interi), `f64` (con la virgola), `bool`, `char`. Rust **non** mescola i tipi da solo: si converte con `as`.

Tra interi `/` è una divisione **intera** e `%` dà il resto. Per farlo controllare dal gioco, scriverai delle **funzioni**:

```rust
fn media(a: i32, b: i32) -> f64 {
    (a + b) as f64 / 2.0
}
```

L'ultima espressione **senza `;`** è il valore restituito.""",
   'println!("{}", 17 / 5);           // 3\nprintln!("{}", 17 % 5);           // 2\nprintln!("{}", 17 as f64 / 5.0);  // 3.4',
   'Completa `minuti_avanzati(totale: i32)` (i minuti che restano tolte le ore piene) e `media(a: i32, b: i32)` (con la virgola).',
   'fn minuti_avanzati(totale: i32) -> i32 {\n    totale % 60\n}\n\nfn media(a: i32, b: i32) -> f64 {\n    (a + b) as f64 / 2.0\n}\n',
   'eq("135 minuti", minuti_avanzati(135), 15);\neq("60 minuti", minuti_avanzati(60), 0);\neq("media 3 e 4", media(3, 4), 3.5);',
   ['`totale % 60`', '`(a + b) as f64 / 2.0`'], start=stub([('minuti_avanzati(totale: i32) -> i32', '-1'), ('media(a: i32, b: i32) -> f64', '0.0')])),
 L('04-format', 'Creare testo: format!',
   """`format!` funziona come `println!` ma **restituisce** una `String` invece di stamparla. `{:.2}` scrive due decimali:

```rust
let nome = "Ada";
let lv = 7;
format!("{nome} lv{lv}")     // "Ada lv7"
format!("{:.2}", 2.5)        // "2.50"
```""",
   'let s = format!("{} ha {} anni", "Luna", 12);\nprintln!("{s}");',
   'Completa `scheda(nome: &str, livello: i32, oro: f64) -> String` → ad esempio `"Luna lv4 - 12.50 oro"`.',
   'fn scheda(nome: &str, livello: i32, oro: f64) -> String {\n    format!("{nome} lv{livello} - {oro:.2} oro")\n}\n',
   'eq("Luna", scheda("Luna", 4, 12.5), "Luna lv4 - 12.50 oro".to_string());\neq("Bob", scheda("Bob", 10, 3.0), "Bob lv10 - 3.00 oro".to_string());',
   ['`format!("{nome} lv{livello} - {oro:.2} oro")`', 'Niente `;` alla fine: è il valore restituito.'], start=stub([('scheda(nome: &str, livello: i32, oro: f64) -> String', 'String::new()')])),
 L('05-const', 'Costanti: const',
   """Le costanti si scrivono con `const`, il nome in MAIUSCOLO e il tipo **obbligatorio**:

```rust
const VITA_MASSIMA: i32 = 100;
```""",
   'const PI_GRECO: f64 = 3.14159;\n\nfn main() {\n    println!("{}", 2.0 * PI_GRECO);\n}',
   'Dichiara `const SECONDI_ORA: i32 = 3600;` e completa `secondi(ore: i32, minuti: i32)` usandola.',
   'const SECONDI_ORA: i32 = 3600;\n\nfn secondi(ore: i32, minuti: i32) -> i32 {\n    ore * SECONDI_ORA + minuti * 60\n}\n',
   'eq("costante", SECONDI_ORA, 3600);\neq("1h30", secondi(1, 30), 5400);\neq("0h1", secondi(0, 1), 60);',
   ['`const SECONDI_ORA: i32 = 3600;` fuori dalla funzione.', 'Un minuto sono 60 secondi.'], start=stub([('secondi(ore: i32, minuti: i32) -> i32', '0')])),
 P('06-prevedi', 'Leggere il codice',
   'Ricorda: tra interi `/` è intera; `print!` non va a capo; un `f64` con valore intero si stampa senza decimali (`3`), ma `{:.1}` ne mostra uno.',
   'print!("a");\nprintln!("b");',
   main('let x = 7;\nlet y = 2;\nprintln!("{}", x / y);\nprintln!("{}", x % y);\nprintln!("{}", x as f64 / y as f64);\nprintln!("{x} + {y} = {}", x + y);\nprintln!("{}", x > y);\nprintln!("{:.1}", 3.0);\nprint!("A");\nprintln!("B");'),
   ['`7 as f64 / 2 as f64` fa 3.5.', '`{:.1}` con 3.0 stampa `3.0`.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti.', [
   ('Scrivi `totale(prezzo: i32, quantita: i32) -> i32`.', 'eq("totale", totale(12, 5), 60);', ['`prezzo * quantita` senza `;`.', 'Il tipo restituito dopo `->`.']),
   ('Aggiungi `scontato(prezzo: i32, sconto: i32) -> f64` (sconto in percentuale).', 'eq("20%", scontato(50, 20), 40.0);\neq("15%", scontato(10, 15), 8.5);', ['`(prezzo * (100 - sconto)) as f64 / 100.0`', 'Converti con `as f64`.']),
   ('Aggiungi `scontrino(quantita: i32, prezzo: i32) -> String` → `"5 pozioni x 12 = 60"`.', 'eq("scontrino", scontrino(5, 12), "5 pozioni x 12 = 60".to_string());', ['Usa `format!`.', 'Riusa `totale`.']),
 ], 'fn totale(prezzo: i32, quantita: i32) -> i32 {\n    prezzo * quantita\n}\n\nfn scontato(prezzo: i32, sconto: i32) -> f64 {\n    (prezzo * (100 - sconto)) as f64 / 100.0\n}\n\nfn scontrino(quantita: i32, prezzo: i32) -> String {\n    format!("{} pozioni x {} = {}", quantita, prezzo, totale(prezzo, quantita))\n}\n', SCRIVI))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'bool, if, else if, if come espressione, && || !, match', [
 L('01-bool', 'Vero o falso: bool',
   """I confronti (`==`, `!=`, `<`, `>`, `<=`, `>=`) danno un `bool`: `true` o `false`.

```rust
let vite = 0;
let sconfitto = vite == 0;   // true
```""",
   'println!("{}", 5 > 3);',
   'Completa `sconfitto(vite: i32) -> bool`: vero se le vite sono 0 o meno.',
   'fn sconfitto(vite: i32) -> bool {\n    vite <= 0\n}\n',
   'eq("0 vite", sconfitto(0), true);\neq("3 vite", sconfitto(3), false);\neq("-1", sconfitto(-1), true);',
   ['`vite <= 0` senza `;`.', 'Il confronto è già un `bool`.'], start=stub([('sconfitto(vite: i32) -> bool', 'false')])),
 L('02-if', 'Se... altrimenti: if ed else',
   """Niente parentesi attorno alla condizione, ma le graffe sono obbligatorie:

```rust
if punti >= 100 {
    println!("Superato!");
} else {
    println!("Riprova");
}
```""",
   'let eta = 15;\nif eta >= 18 {\n    println!("maggiorenne");\n} else {\n    println!("minorenne");\n}',
   'Completa `segno(n: i32) -> &\'static str`: `"positivo"` se n è maggiore di 0, altrimenti `"non positivo"`.',
   "fn segno(n: i32) -> &'static str {\n    if n > 0 {\n        return \"positivo\";\n    } else {\n        return \"non positivo\";\n    }\n}\n",
   'eq("5", segno(5), "positivo");\neq("-2", segno(-2), "non positivo");\neq("0", segno(0), "non positivo");',
   ['La condizione è `n > 0`.', "`&'static str` è un testo scritto direttamente nel programma."], start=stub([("segno(n: i32) -> &'static str", '""')])),
 L('03-else-if', 'Più casi: else if',
   """```rust
if voto >= 9 {
    "ottimo"
} else if voto >= 6 {
    "sufficiente"
} else {
    "insufficiente"
}
```""",
   'let t = 18;\nif t > 25 {\n    println!("caldo");\n} else if t > 15 {\n    println!("mite");\n} else {\n    println!("freddo");\n}',
   "Completa `rango(punti: i32) -> &'static str`: `\"oro\"` se almeno 90, `\"argento\"` se almeno 70, `\"bronzo\"` se almeno 50, altrimenti `\"nessuno\"`.",
   "fn rango(punti: i32) -> &'static str {\n    if punti >= 90 {\n        \"oro\"\n    } else if punti >= 70 {\n        \"argento\"\n    } else if punti >= 50 {\n        \"bronzo\"\n    } else {\n        \"nessuno\"\n    }\n}\n",
   'eq("95", rango(95), "oro");\neq("70", rango(70), "argento");\neq("55", rango(55), "bronzo");\neq("10", rango(10), "nessuno");',
   ['Parti dalla soglia più alta.', 'Ogni ramo restituisce un testo senza `;`.'], start=stub([("rango(punti: i32) -> &'static str", '""')])),
 L('04-if-espressione', 'if è un\'espressione',
   """In Rust `if`/`else` **produce un valore**: si può assegnare a una variabile (non esiste l'operatore ternario).

```rust
let max = if a > b { a } else { b };
```""",
   'let n = 7;\nlet tipo = if n % 2 == 0 { "pari" } else { "dispari" };\nprintln!("{tipo}");',
   'Completa `massimo3(a: i32, b: i32, c: i32) -> i32` usando `if` come espressione (senza `max`).',
   'fn massimo3(a: i32, b: i32, c: i32) -> i32 {\n    let m = if a > b { a } else { b };\n    if m > c { m } else { c }\n}\n',
   'eq("in mezzo", massimo3(3, 9, 4), 9);\neq("ultimo", massimo3(1, 2, 3), 3);\neq("primo", massimo3(5, 5, -1), 5);',
   ['`let m = if a > b { a } else { b };`', 'Poi confronta `m` con `c`.'], start=stub([('massimo3(a: i32, b: i32, c: i32) -> i32', '0')])),
 L('05-logici', 'Combinare condizioni',
   """`&&` (e), `||` (o), `!` (non):

```rust
if eta >= 12 && biglietto { ... }
if !piove { ... }
```""",
   'let pioggia = false;\nprintln!("{}", !pioggia);',
   'Completa `puo_entrare(eta: i32, biglietto: bool) -> bool`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   'fn puo_entrare(eta: i32, biglietto: bool) -> bool {\n    (eta >= 12 && biglietto) || eta >= 65\n}\n',
   'eq("ragazzo con biglietto", puo_entrare(14, true), true);\neq("ragazzo senza", puo_entrare(14, false), false);\neq("bambino", puo_entrare(8, true), false);\neq("anziano", puo_entrare(70, false), true);',
   ['Due casi uniti da `||`.', 'Restituisci direttamente l\'espressione.'], start=stub([('puo_entrare(eta: i32, biglietto: bool) -> bool', 'false')])),
 L('06-match', 'Scegliere tra tanti: match',
   """`match` confronta un valore con dei **modelli** e deve coprirli **tutti** (`_` è "tutto il resto"). Accetta più valori con `|` e intervalli con `..=`:

```rust
let tipo = match giorno {
    6 | 7 => "weekend",
    1 => "lunedì",
    _ => "feriale",
};
let fascia = match eta {
    0..=12 => "bambino",
    _ => "grande",
};
```""",
   'let voto = 7;\nlet g = match voto {\n    9 | 10 => "ottimo",\n    6..=8 => "buono",\n    _ => "da rifare",\n};\nprintln!("{g}");',
   'Completa `valore(rarita: &str) -> i32` con un `match`: `"comune"` → 1, `"raro"` → 5, `"epico"` o `"leggendario"` → 20, altrimenti 0.',
   'fn valore(rarita: &str) -> i32 {\n    match rarita {\n        "comune" => 1,\n        "raro" => 5,\n        "epico" | "leggendario" => 20,\n        _ => 0,\n    }\n}\n',
   'eq("comune", valore("comune"), 1);\neq("raro", valore("raro"), 5);\neq("leggendario", valore("leggendario"), 20);\neq("altro", valore("boh"), 0);',
   ['`match rarita { "comune" => 1, ... }`', 'Più valori con `|`; `_ => 0` per il resto.'], start=stub([('valore(rarita: &str) -> i32', '-1')])),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `pedaggio(eta: i32) -> i32` con un `match` e gli intervalli: 0 sotto i 10 anni, 2 dai 65 in su, altrimenti 5.', 'eq("bambino", pedaggio(6), 0);\neq("adulto", pedaggio(30), 5);\neq("10 anni", pedaggio(10), 5);\neq("anziano", pedaggio(70), 2);', ['`0..=9 => 0,`', '`65.. => 2,`']),
   ('Aggiungi `puo_passare(eta: i32, monete: i32) -> bool`.', 'eq("bastano", puo_passare(30, 5), true);\neq("non bastano", puo_passare(30, 4), false);', ['`monete >= pedaggio(eta)`', 'Riusa `pedaggio`.']),
   ('Aggiungi `messaggio(eta: i32, monete: i32) -> String`: `"Passa pure"` oppure `"Ti mancano N monete"`.', 'eq("passa", messaggio(30, 9), "Passa pure".to_string());\neq("mancano", messaggio(30, 2), "Ti mancano 3 monete".to_string());', ['Un `if` come espressione.', '`"Passa pure".to_string()` e `format!(...)`.']),
 ], 'fn pedaggio(eta: i32) -> i32 {\n    match eta {\n        i32::MIN..=9 => 0,\n        65.. => 2,\n        _ => 5,\n    }\n}\n\nfn puo_passare(eta: i32, monete: i32) -> bool {\n    monete >= pedaggio(eta)\n}\n\nfn messaggio(eta: i32, monete: i32) -> String {\n    if puo_passare(eta, monete) {\n        "Passa pure".to_string()\n    } else {\n        format!("Ti mancano {} monete", pedaggio(eta) - monete)\n    }\n}\n', SCRIVI))

# ------------------------------------------------------------ 3
sec('Ripetere', 'for e intervalli, step_by, while, loop, break e continue, annidati', [
 O('01-for', 'Il ciclo for',
   """`for` scorre un **intervallo**: `1..=5` va da 1 a 5 inclusi, `0..5` da 0 a 4.

```rust
for i in 1..=3 {
    println!("giro {i}");
}
```""",
   'for i in 1..=3 {\n    println!("{}", i * 10);\n}',
   'Stampa i numeri da 1 a 5, uno per riga.',
   main('for i in 1..=5 {\n    println!("{i}");\n}'),
   '1\n2\n3\n4\n5',
   ['`for i in 1..=5`', '`println!("{i}");`']),
 L('02-step', 'Passi e conto alla rovescia',
   """```rust
for i in (0..=10).step_by(2) { }   // 0, 2, 4, ... 10
for i in (1..=5).rev() { }         // 5, 4, 3, 2, 1
```

Un **accumulatore** raccoglie il risultato giro dopo giro (deve essere `mut`).""",
   'let mut somma = 0;\nfor i in 1..=10 {\n    somma += i;\n}\nprintln!("{somma}");',
   'Completa `somma_pari(n: i32) -> i32`: la somma dei pari da 2 a n, usando `step_by`.',
   'fn somma_pari(n: i32) -> i32 {\n    let mut totale = 0;\n    for i in (2..=n).step_by(2) {\n        totale += i;\n    }\n    totale\n}\n',
   'eq("fino a 10", somma_pari(10), 30);\neq("fino a 7", somma_pari(7), 12);\neq("fino a 1", somma_pari(1), 0);',
   ['`for i in (2..=n).step_by(2)`', 'Alla fine scrivi `totale` senza `;`.'], start=stub([('somma_pari(n: i32) -> i32', '-1')])),
 L('03-while', 'Finché è vero: while',
   """```rust
let mut n = 1;
while n < 100 {
    n *= 2;
}
```""",
   'let mut vite = 3;\nwhile vite > 0 {\n    println!("{vite}");\n    vite -= 1;\n}',
   'Completa `anni_per_raddoppio(iniziali: f64) -> i32`: ogni anno +10% (`soldi *= 1.1`); quanti anni per arrivare almeno al doppio?',
   'fn anni_per_raddoppio(iniziali: f64) -> i32 {\n    let mut soldi = iniziali;\n    let mut anni = 0;\n    while soldi < iniziali * 2.0 {\n        soldi *= 1.1;\n        anni += 1;\n    }\n    anni\n}\n',
   'eq("da 100", anni_per_raddoppio(100.0), 8);\neq("da 1", anni_per_raddoppio(1.0), 8);',
   ['Copia in un `let mut soldi`.', 'In Rust non c\'è `++`: usa `anni += 1`.'], start=stub([('anni_per_raddoppio(iniziali: f64) -> i32', '0')])),
 L('04-loop', 'Ciclo infinito: loop',
   """`loop` ripete per sempre finché non incontra `break`. Il `break` può anche **restituire un valore**:

```rust
let mut n = 1;
let risultato = loop {
    n *= 2;
    if n > 100 {
        break n;
    }
};
```""",
   'let mut x = 0;\nloop {\n    x += 3;\n    if x > 10 { break; }\n}\nprintln!("{x}");',
   'Completa `somma_cifre(numero: u32) -> u32` con un `loop` (per 0 dà 0).',
   'fn somma_cifre(numero: u32) -> u32 {\n    let mut n = numero;\n    let mut s = 0;\n    loop {\n        s += n % 10;\n        n /= 10;\n        if n == 0 {\n            break s;\n        }\n    }\n}\n',
   'eq("2024", somma_cifre(2024), 8);\neq("999", somma_cifre(999), 27);\neq("0", somma_cifre(0), 0);',
   ['`s += n % 10;` poi `n /= 10;`', 'Quando `n == 0`, `break s`.'], start=stub([('somma_cifre(numero: u32) -> u32', '1')])),
 L('05-break-continue', 'break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro dopo""",
   'for i in 1..=10 {\n    if i % 2 == 0 { continue; }\n    if i > 7 { break; }\n    println!("{i}");\n}',
   'Completa `primo_divisore(n: u32) -> u32`: il più piccolo divisore di n maggiore di 1 (per un primo è n). Usa `break`.',
   'fn primo_divisore(n: u32) -> u32 {\n    let mut d = 2;\n    while d < n {\n        if n % d == 0 {\n            break;\n        }\n        d += 1;\n    }\n    d\n}\n',
   'eq("91", primo_divisore(91), 7);\neq("primo", primo_divisore(13), 13);\neq("pari", primo_divisore(100), 2);',
   ['Un `let mut d = 2` e un ciclo `while d < n`.', 'Appena `n % d == 0`, `break`.'], start=stub([('primo_divisore(n: u32) -> u32', '0')])),
 O('06-annidati', 'Cicli annidati',
   """```rust
for r in 1..=2 {
    for c in 1..=3 {
        print!("{} ", r * c);
    }
    println!();
}
```""",
   'for i in 1..=3 {\n    println!("{}", "*".repeat(i));\n}',
   'Stampa la piramide rovesciata di 4 righe (`****`, `***`, `**`, `*`) con **due cicli annidati** (senza `repeat`).',
   main('for r in (1..=4).rev() {\n    for _ in 0..r {\n        print!("*");\n    }\n    println!();\n}'),
   '****\n***\n**\n*',
   ['Il ciclo esterno: `for r in (1..=4).rev()`.', 'Quello interno stampa `*` con `print!`.']),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `fattoriale(n: u64) -> u64`.', 'eq("5!", fattoriale(5), 120);\neq("0!", fattoriale(0), 1);\neq("15!", fattoriale(15), 1307674368000);', ['Accumulatore `let mut r = 1;`', '`for i in 2..=n`']),
   ('Aggiungi `scale(piani: i32) -> i32`: quante scale se ognuna sale 3 piani (con `while`).', 'eq("10 piani", scale(10), 4);\neq("9 piani", scale(9), 3);\neq("0", scale(0), 0);', ['Due contatori.', '`while saliti < piani`']),
   ('Aggiungi `primo(n: u32) -> bool`.', 'eq("2", primo(2), true);\neq("97", primo(97), true);\neq("91", primo(91), false);\neq("1", primo(1), false);', ['Minori di 2: falso.', 'Prova i divisori finché `d * d <= n`.']),
 ], 'fn fattoriale(n: u64) -> u64 {\n    let mut r = 1;\n    for i in 2..=n {\n        r *= i;\n    }\n    r\n}\n\nfn scale(piani: i32) -> i32 {\n    let mut saliti = 0;\n    let mut n = 0;\n    while saliti < piani {\n        saliti += 3;\n        n += 1;\n    }\n    n\n}\n\nfn primo(n: u32) -> bool {\n    if n < 2 {\n        return false;\n    }\n    let mut d = 2;\n    while d * d <= n {\n        if n % d == 0 {\n            return false;\n        }\n        d += 1;\n    }\n    true\n}\n', SCRIVI))

# ------------------------------------------------------------ 4
sec('Funzioni e ownership', 'funzioni, tuple, ownership e clone, prestiti &, prestiti &mut, ricorsione', [
 L('01-fn', 'Scrivere una funzione',
   """Una funzione dichiara il tipo di ogni parametro e, dopo `->`, quello del risultato. Il valore restituito è l'ultima espressione **senza `;`** (oppure si usa `return`):

```rust
fn area(base: i32, altezza: i32) -> i32 {
    base * altezza
}
```

I nomi in Rust si scrivono in `snake_case`.""",
   'fn doppio(n: i32) -> i32 {\n    n * 2\n}',
   'Scrivi `perimetro(base: i32, altezza: i32) -> i32` e `cubo(n: i32) -> i32`.',
   'fn perimetro(base: i32, altezza: i32) -> i32 {\n    2 * (base + altezza)\n}\n\nfn cubo(n: i32) -> i32 {\n    n * n * n\n}\n',
   'eq("3x4", perimetro(3, 4), 14);\neq("1x1", perimetro(1, 1), 4);\neq("cubo", cubo(3), 27);',
   ['`fn perimetro(base: i32, altezza: i32) -> i32 { ... }`', 'Ultima riga senza `;`.'], start=SCRIVI),
 L('02-tuple', 'Più risultati: tuple',
   """Una funzione può restituire **più valori** in una **tupla**; chi la chiama può separarli:

```rust
fn dividi(a: i32, b: i32) -> (i32, i32) {
    (a / b, a % b)
}
let (q, r) = dividi(17, 5);   // q = 3, r = 2
let t = dividi(17, 5);
t.0                           // 3
```""",
   'let punto = (3, 4);\nprintln!("{}", punto.0 + punto.1);',
   'Scrivi `min_max(v: &[i32]) -> (i32, i32)` (il minimo e il massimo) con un ciclo. `&[i32]` è una lista di interi in prestito.',
   'fn min_max(v: &[i32]) -> (i32, i32) {\n    let mut lo = v[0];\n    let mut hi = v[0];\n    for &x in v {\n        if x < lo {\n            lo = x;\n        }\n        if x > hi {\n            hi = x;\n        }\n    }\n    (lo, hi)\n}\n',
   'eq("min e max", min_max(&[4, -2, 9, 3]), (-2, 9));\neq("uno solo", min_max(&[7]), (7, 7));',
   ['Parti dal primo elemento per entrambi.', '`for &x in v` prende i valori.'], start=stub([('min_max(v: &[i32]) -> (i32, i32)', '(0, 0)')])),
 L('03-ownership', 'Ownership: chi possiede un valore',
   """In Rust ogni valore ha **un solo proprietario**. Assegnando una `String` a un'altra variabile, o passandola a una funzione, la proprietà si **sposta** (*move*) e la vecchia variabile non si può più usare. Per avere una copia vera si usa `.clone()`:

```rust
let a = String::from("drago");
let b = a;            // a è stata spostata in b
// println!("{a}");   // ERRORE: a non è più valida
let c = b.clone();    // copia: b e c sono valide
```

I numeri (`i32`, `f64`, `bool`…) invece si copiano da soli.""",
   'let a = String::from("pixel");\nlet b = a.clone();\nprintln!("{a} {b}");',
   'Scrivi `raddoppia(s: String) -> String` che restituisce il testo ripetuto due volte (`"ab"` → `"abab"`). Nel test la stringa viene usata anche **dopo** la chiamata: per questo chi chiama passa un `clone()`.',
   'fn raddoppia(s: String) -> String {\n    let copia = s.clone();\n    s + &copia\n}\n',
   'let parola = String::from("ab");\neq("doppia", raddoppia(parola.clone()), "abab".to_string());\neq("ancora valida", parola, "ab".to_string());',
   ['`let copia = s.clone();`', '`s + &copia` unisce una `String` e un prestito.'], start=stub([('raddoppia(s: String) -> String', 's')])),
 L('04-prestiti', 'Prendere in prestito: &',
   """Spesso una funzione deve solo **leggere** un valore: allora lo prende **in prestito** con `&`, senza diventarne proprietaria. Chi chiama passa `&valore` e può continuare a usarlo:

```rust
fn lunghezza(s: &String) -> usize {
    s.len()
}
let nome = String::from("Ada");
lunghezza(&nome);
println!("{nome}");   // nome è ancora valida
```

Per i testi si usa di solito `&str`, che accetta sia `&String` sia `"testo"`.""",
   'fn conta_a(s: &str) -> usize {\n    s.matches(\'a\').count()\n}',
   'Scrivi `piu_lunga<\'a>(a: &\'a str, b: &\'a str) -> &\'a str`: la più lunga delle due (a parità, la prima). Non preoccuparti di `\'a`: dice solo che il risultato vive quanto gli argomenti.',
   "fn piu_lunga<'a>(a: &'a str, b: &'a str) -> &'a str {\n    if b.len() > a.len() {\n        b\n    } else {\n        a\n    }\n}\n",
   'let x = String::from("drago");\nlet y = String::from("re");\neq("drago", piu_lunga(&x, &y), "drago");\neq("pari", piu_lunga("elfo", "orco"), "elfo");\neq("ancora mie", x.len() + y.len(), 7);',
   ['`.len()` dà la lunghezza.', 'Restituisci `a` o `b` così come sono.'], start="fn piu_lunga<'a>(a: &'a str, b: &'a str) -> &'a str {\n    // scrivi qui\n    b\n}\n"),
 L('05-mut-ref', 'Prestiti modificabili: &mut',
   """Con `&mut` una funzione può **modificare** il valore di chi la chiama. La variabile deve essere `mut` e si passa con `&mut`; dentro, `*` accede al valore:

```rust
fn raddoppia(n: &mut i32) {
    *n *= 2;
}
let mut oro = 5;
raddoppia(&mut oro);   // oro ora vale 10
```""",
   'fn azzera(x: &mut i32) {\n    *x = 0;\n}',
   'Scrivi `colpisci(vita: &mut i32, danno: i32)` (vita minima 0) e `aggiungi_bonus(punti: &mut Vec<i32>, bonus: i32)` che aggiunge `bonus` a ogni elemento.',
   'fn colpisci(vita: &mut i32, danno: i32) {\n    *vita = (*vita - danno).max(0);\n}\n\nfn aggiungi_bonus(punti: &mut Vec<i32>, bonus: i32) {\n    for p in punti.iter_mut() {\n        *p += bonus;\n    }\n}\n',
   'let mut pv = 10;\ncolpisci(&mut pv, 4);\neq("colpo", pv, 6);\ncolpisci(&mut pv, 50);\neq("minimo 0", pv, 0);\nlet mut v = vec![1, 2, 3];\naggiungi_bonus(&mut v, 10);\neq("bonus", v, vec![11, 12, 13]);',
   ['`*vita = (*vita - danno).max(0);`', '`for p in punti.iter_mut() { *p += bonus; }`'], start=SCRIVI),
 L('06-ricorsione', 'Ricorsione',
   """Una funzione **ricorsiva** chiama sé stessa su un problema più piccolo, fino a un caso base:

```rust
fn fattoriale(n: u64) -> u64 {
    if n <= 1 { 1 } else { n * fattoriale(n - 1) }
}
```""",
   'fn somma(n: u32) -> u32 {\n    if n == 0 { 0 } else { n + somma(n - 1) }\n}',
   'Scrivi in modo ricorsivo `potenza(b: i64, e: u32) -> i64` e `fib(n: u32) -> u32`.',
   'fn potenza(b: i64, e: u32) -> i64 {\n    if e == 0 {\n        1\n    } else {\n        b * potenza(b, e - 1)\n    }\n}\n\nfn fib(n: u32) -> u32 {\n    if n < 2 {\n        n\n    } else {\n        fib(n - 1) + fib(n - 2)\n    }\n}\n',
   'eq("2^10", potenza(2, 10), 1024);\neq("3^0", potenza(3, 0), 1);\neq("fib 10", fib(10), 55);\neq("fib 0", fib(0), 0);',
   ['`potenza`: caso base `e == 0`.', '`fib`: casi base `n < 2`.'], start=stub([('potenza(b: i64, e: u32) -> i64', '0'), ('fib(n: u32) -> u32', '1')])),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni.', [
   ('Scrivi `in_fahrenheit(c: f64) -> f64` e `in_celsius(f: f64) -> f64`.', 'eq("100 C", in_fahrenheit(100.0), 212.0);\neq("212 F", in_celsius(212.0), 100.0);', ['`c * 9.0 / 5.0 + 32.0`', 'Il contrario: `(f - 32.0) * 5.0 / 9.0`.']),
   ('Aggiungi `media(valori: &[f64]) -> f64` (0 se vuota).', 'eq("tre", media(&[1.0, 2.0, 6.0]), 3.0);\neq("nessuno", media(&[]), 0.0);', ['`valori.is_empty()`', 'Dividi per `valori.len() as f64`.']),
   ('Aggiungi `mcd(a: u32, b: u32) -> u32` ricorsivo (Euclide).', 'eq("12 e 18", mcd(12, 18), 6);\neq("17 e 5", mcd(17, 5), 1);\neq("con 0", mcd(7, 0), 7);', ['Caso base `b == 0`.', '`mcd(b, a % b)`']),
 ], 'fn in_fahrenheit(c: f64) -> f64 {\n    c * 9.0 / 5.0 + 32.0\n}\n\nfn in_celsius(f: f64) -> f64 {\n    (f - 32.0) * 5.0 / 9.0\n}\n\nfn media(valori: &[f64]) -> f64 {\n    if valori.is_empty() {\n        return 0.0;\n    }\n    let mut s = 0.0;\n    for v in valori {\n        s += v;\n    }\n    s / valori.len() as f64\n}\n\nfn mcd(a: u32, b: u32) -> u32 {\n    if b == 0 { a } else { mcd(b, a % b) }\n}\n', SCRIVI))

# ------------------------------------------------------------ 5
sec('Stringhe', 'String e &str, chars, cercare e sostituire, costruire, split e join, parse', [
 L('01-string', 'String e &str',
   """Rust ha due tipi di testo:

- `&str`: un testo **in prestito** (come `"ciao"` scritto nel codice)
- `String`: un testo **posseduto**, che può crescere

```rust
let s: &str = "pixel";
let mut t = String::from("Ciao");
t.push_str(", mondo");
t.push('!');
s.len()                // 5
s.to_uppercase()       // "PIXEL" (una String)
```""",
   'let mut s = String::from("drago");\ns.push_str(" rosso");\nprintln!("{} {}", s, s.len());',
   'Completa `saluto(nome: &str) -> String`: `"Ciao, NOME!"` con il nome in maiuscolo, costruendo una `String` con `push_str` e `push`.',
   "fn saluto(nome: &str) -> String {\n    let mut s = String::from(\"Ciao, \");\n    s.push_str(&nome.to_uppercase());\n    s.push('!');\n    s\n}\n",
   'eq("Ada", saluto("Ada"), "Ciao, ADA!".to_string());\neq("bob", saluto("bob"), "Ciao, BOB!".to_string());',
   ['`String::from("Ciao, ")`', "`s.push_str(&nome.to_uppercase()); s.push('!');`"], start=stub([('saluto(nome: &str) -> String', 'String::new()')])),
 L('02-chars', 'Le lettere: chars',
   """Le stringhe non si leggono con `s[0]`: si scorrono con `.chars()`, che dà i caratteri uno a uno:

```rust
for c in "R2D2".chars() {
    if c.is_ascii_digit() { ... }
}
"pixel".chars().count()        // 5
"pixel".chars().rev().collect::<String>()   // "lexip"
c.to_digit(10)                 // Some(2) per '2'
```""",
   'let mut lettere = 0;\nfor c in "Ciao 42".chars() {\n    if c.is_alphabetic() {\n        lettere += 1;\n    }\n}\nprintln!("{lettere}");',
   'Completa `somma_cifre(s: &str) -> u32`: la somma di tutte le cifre presenti nel testo (`"R2-D2"` → 4).',
   'fn somma_cifre(s: &str) -> u32 {\n    let mut t = 0;\n    for c in s.chars() {\n        if let Some(v) = c.to_digit(10) {\n            t += v;\n        }\n    }\n    t\n}\n',
   'eq("R2-D2", somma_cifre("R2-D2"), 4);\neq("data", somma_cifre("3/12"), 6);\neq("nessuna", somma_cifre("ciao"), 0);',
   ['`for c in s.chars()`', '`if let Some(v) = c.to_digit(10) { t += v; }`'], start=stub([('somma_cifre(s: &str) -> u32', '1')])),
 L('03-cercare', 'Cercare e sostituire',
   """```rust
"banana".contains("nan")          // true
"banana".starts_with("ba")        // true
"banana".find("na")               // Some(2), oppure None
"banana".replace("a", "o")        // "bonono"
"  re ".trim()                    // "re"
"Ciao".to_lowercase()
```""",
   'let f = "il drago rosso";\nprintln!("{} {:?}", f.contains("drago"), f.find("rosso"));',
   'Completa `stessa_parola(a: &str, b: &str) -> bool` (uguali ignorando maiuscole e spazi ai lati) e `censura(frase: &str, parola: &str) -> String` (ogni occorrenza diventa tanti `*`).',
   'fn stessa_parola(a: &str, b: &str) -> bool {\n    a.trim().to_lowercase() == b.trim().to_lowercase()\n}\n\nfn censura(frase: &str, parola: &str) -> String {\n    frase.replace(parola, &"*".repeat(parola.len()))\n}\n',
   'eq("maiuscole", stessa_parola("Drago", "DRAGO"), true);\neq("spazi", stessa_parola("  elfo ", "Elfo"), true);\neq("diverse", stessa_parola("orco", "orchi"), false);\neq("censura", censura("un bug e un altro bug", "bug"), "un *** e un altro ***".to_string());',
   ['`trim()` e `to_lowercase()` su entrambe.', '`frase.replace(parola, &"*".repeat(parola.len()))`'], start=stub([('stessa_parola(a: &str, b: &str) -> bool', 'a == b'), ('censura(frase: &str, parola: &str) -> String', 'frase.to_string()')])),
 L('04-split', 'Spezzare e unire',
   """- `s.split_whitespace()` spezza sugli spazi (anche doppi)
- `s.split(',')` spezza su un carattere
- `.collect::<Vec<&str>>()` raccoglie i pezzi in un vettore
- `pezzi.join("-")` li unisce

```rust
let p: Vec<&str> = "a b  c".split_whitespace().collect();
p.join("/")   // "a/b/c"
```""",
   'let p: Vec<&str> = "rosso verde blu".split_whitespace().collect();\nprintln!("{} {}", p.len(), p.join("+"));',
   'Completa `slug(titolo: &str) -> String`: minuscolo e parole unite da trattini (`"  Il Drago  Rosso "` → `"il-drago-rosso"`).',
   'fn slug(titolo: &str) -> String {\n    let minuscolo = titolo.to_lowercase();\n    let parole: Vec<&str> = minuscolo.split_whitespace().collect();\n    parole.join("-")\n}\n',
   'eq("titolo", slug("  Il Drago  Rosso "), "il-drago-rosso".to_string());\neq("una parola", slug("Pixel"), "pixel".to_string());',
   ['Salva prima `to_lowercase()` in una variabile.', '`split_whitespace().collect()` e poi `join("-")`.'], start=stub([('slug(titolo: &str) -> String', 'String::new()')])),
 L('05-costruire', 'Costruire testo pezzo per pezzo',
   """Una `String` `mut` si può far crescere in un ciclo; `push` aggiunge un carattere e `+=` un testo:

```rust
let mut s = String::new();
for i in 0..3 {
    s += "ab";
}
s.push('!');
```""",
   'let mut s = String::new();\nfor c in [\'a\', \'b\', \'c\'] {\n    s.push(c);\n    s.push(\'-\');\n}\nprintln!("{s}");',
   'Completa `quadrato(n: usize) -> String`: n righe di n `#` separate da `"\\n"` (senza a capo finale).',
   "fn quadrato(n: usize) -> String {\n    let mut s = String::new();\n    for r in 0..n {\n        if r > 0 {\n            s.push('\\n');\n        }\n        for _ in 0..n {\n            s.push('#');\n        }\n    }\n    s\n}\n",
   'eq("2", quadrato(2), "##\\n##".to_string());\neq("3", quadrato(3), "###\\n###\\n###".to_string());\neq("0", quadrato(0), String::new());',
   ["`s.push('#')` in un ciclo annidato.", "Aggiungi `'\\n'` solo tra le righe."], start=stub([('quadrato(n: usize) -> String', 'String::new()')])),
 L('06-parse', 'Da testo a numero: parse',
   """`"42".parse::<i32>()` prova a convertire e restituisce un `Result`: `Ok(42)` oppure `Err(...)` se il testo non è un numero. `unwrap_or` dà un valore di riserva:

```rust
"42".parse::<i32>()               // Ok(42)
"ciao".parse::<i32>().unwrap_or(0)  // 0
let n: i32 = "7".parse().unwrap_or(0);
```""",
   'let n: i32 = "12".parse().unwrap_or(0);\nprintln!("{}", n * 2);',
   'Completa `somma_testi(testi: &[&str]) -> i32`: la somma dei testi che sono numeri validi, ignorando gli altri.',
   'fn somma_testi(testi: &[&str]) -> i32 {\n    let mut t = 0;\n    for x in testi {\n        t += x.parse::<i32>().unwrap_or(0);\n    }\n    t\n}\n',
   'eq("misti", somma_testi(&["3", "ciao", "4", ""]), 7);\neq("negativi", somma_testi(&["-2", "5"]), 3);',
   ['`x.parse::<i32>().unwrap_or(0)`', 'Somma in un ciclo.'], start=stub([('somma_testi(testi: &[&str]) -> i32', '-1')])),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `acronimo(frase: &str) -> String`: le iniziali maiuscole.', 'eq("PNG", acronimo("portable network graphics"), "PNG".to_string());\neq("spazi", acronimo("  ciao  mondo "), "CM".to_string());', ['`for p in frase.split_whitespace()`', '`p.chars().next()` dà la prima lettera (un `Option`).']),
   ('Aggiungi `palindroma(s: &str) -> bool` (ignora spazi e maiuscole).', 'eq("Anna", palindroma("Anna"), true);\neq("frase", palindroma("I topi non avevano nipoti"), true);\neq("no", palindroma("pixel"), false);', ['`s.to_lowercase().replace(" ", "")`', 'Confronta con `p.chars().rev().collect::<String>()`.']),
   ('Aggiungi `conta_vocali(s: &str) -> usize` (a, e, i, o, u, ignorando le maiuscole).', 'eq("vocali", conta_vocali("PixelCode"), 4);\neq("nessuna", conta_vocali("xyz"), 0);', ['`for c in s.to_lowercase().chars()`', '`if "aeiou".contains(c)`']),
 ], 'fn acronimo(frase: &str) -> String {\n    let mut r = String::new();\n    for p in frase.split_whitespace() {\n        if let Some(c) = p.chars().next() {\n            r.push(c.to_ascii_uppercase());\n        }\n    }\n    r\n}\n\nfn palindroma(s: &str) -> bool {\n    let p = s.to_lowercase().replace(" ", "");\n    p == p.chars().rev().collect::<String>()\n}\n\nfn conta_vocali(s: &str) -> usize {\n    let mut n = 0;\n    for c in s.to_lowercase().chars() {\n        if "aeiou".contains(c) {\n            n += 1;\n        }\n    }\n    n\n}\n', SCRIVI))

# ------------------------------------------------------------ 6
sec('Vettori', 'Vec, scorrere con indici, push e pop, insert e remove, sort, contains e position', [
 L('01-vec', 'Vettori: Vec',
   """Un `Vec` è una lista che può crescere. Si crea con la macro `vec!`; gli indici partono da 0 e sono di tipo `usize`:

```rust
let voti = vec![7, 9, 6];
voti[0]          // 7
voti.len()       // 3
voti.is_empty()  // false
voti.last()      // Some(&6)
```

Una funzione che deve solo leggere un vettore lo riceve come `&[i32]` (o `&Vec<i32>`).""",
   'let n = vec![4, 8, 15];\nprintln!("{}", n[1] + n[2]);',
   'Completa `ultimo(v: &[i32]) -> i32`: l\'ultimo elemento, oppure -1 se è vuoto.',
   'fn ultimo(v: &[i32]) -> i32 {\n    if v.is_empty() {\n        return -1;\n    }\n    v[v.len() - 1]\n}\n',
   'eq("tre", ultimo(&[4, 8, 15]), 15);\neq("vuoto", ultimo(&[]), -1);',
   ['`v.is_empty()`', 'L\'ultimo è `v[v.len() - 1]`.'], start=stub([('ultimo(v: &[i32]) -> i32', '0')])),
 L('02-enumerate', 'Scorrere con gli indici',
   """```rust
for v in &voti { println!("{v}"); }
for i in 0..voti.len() { println!("{} {}", i, voti[i]); }
for (i, v) in voti.iter().enumerate() { println!("{i} {v}"); }
```""",
   'let zaino = vec!["spada", "mappa"];\nfor (i, o) in zaino.iter().enumerate() {\n    println!("{}. {}", i + 1, o);\n}',
   'Completa `posizioni_pari(v: &[i32]) -> i32`: la somma degli elementi nelle posizioni pari (0, 2, 4…), usando `enumerate()`.',
   'fn posizioni_pari(v: &[i32]) -> i32 {\n    let mut s = 0;\n    for (i, x) in v.iter().enumerate() {\n        if i % 2 == 0 {\n            s += x;\n        }\n    }\n    s\n}\n',
   'eq("cinque", posizioni_pari(&[10, 1, 20, 2, 30]), 60);\neq("vuoto", posizioni_pari(&[]), 0);',
   ['`for (i, x) in v.iter().enumerate()`', 'Somma solo se `i % 2 == 0`.'], start=stub([('posizioni_pari(v: &[i32]) -> i32', '-1')])),
 L('03-push', 'Aggiungere: push',
   """Un vettore `mut` si può far crescere:

```rust
let mut zaino: Vec<String> = Vec::new();
zaino.push(String::from("spada"));
zaino.pop();       // toglie l'ultimo: Some(...) oppure None
```""",
   'let mut n = vec![1, 2];\nn.push(3);\nprintln!("{:?}", n);',
   'Completa `pari(numeri: &[i32]) -> Vec<i32>`: un nuovo vettore con i soli pari (con un ciclo e `push`).',
   'fn pari(numeri: &[i32]) -> Vec<i32> {\n    let mut r = Vec::new();\n    for &n in numeri {\n        if n % 2 == 0 {\n            r.push(n);\n        }\n    }\n    r\n}\n',
   'eq("pari", pari(&[1, 2, 3, 4, 6]), vec![2, 4, 6]);\neq("nessuno", pari(&[1, 3]), vec![]);',
   ['`let mut r = Vec::new();`', '`r.push(n)` se è pari.'], start=stub([('pari(numeri: &[i32]) -> Vec<i32>', 'numeri.to_vec()')])),
 L('04-remove', 'Togliere e inserire',
   """```rust
lista.insert(0, x);     // inserisce in testa
lista.remove(0)         // toglie il primo e lo restituisce
lista[1] = y;           // sostituisce
```""",
   'let mut c = vec!["Ada", "Bob"];\nc.insert(0, "Zoe");\nprintln!("{:?}", c);',
   'Completa `turno(coda: &mut Vec<String>, nuovo: &str) -> String`: aggiunge `nuovo` in fondo, toglie il primo e lo restituisce.',
   'fn turno(coda: &mut Vec<String>, nuovo: &str) -> String {\n    coda.push(nuovo.to_string());\n    coda.remove(0)\n}\n',
   'let mut c = vec!["Ada".to_string(), "Bob".to_string()];\neq("esce il primo", turno(&mut c, "Cid"), "Ada".to_string());\neq("coda", c, vec!["Bob".to_string(), "Cid".to_string()]);',
   ['`coda.push(nuovo.to_string());`', '`coda.remove(0)` restituisce l\'elemento tolto.'], start=stub([('turno(coda: &mut Vec<String>, nuovo: &str) -> String', 'String::new()')])),
 L('05-sort', 'Ordinare',
   """- `v.sort()` ordina **sul posto** (serve `mut`)
- `v.reverse()` rovescia
- `v.dedup()` toglie i doppioni **consecutivi** (dopo `sort`, tutti)
- `v.to_vec()` copia un `&[i32]` in un nuovo `Vec`""",
   'let mut v = vec![5, 20, 3];\nv.sort();\nprintln!("{:?}", v);',
   'Completa `podio(punteggi: &[i32]) -> Vec<i32>`: i 3 punteggi più alti, dal più alto.',
   'fn podio(punteggi: &[i32]) -> Vec<i32> {\n    let mut c = punteggi.to_vec();\n    c.sort();\n    c.reverse();\n    c.truncate(3);\n    c\n}\n',
   'let p = vec![40, 90, 10, 70, 85];\neq("podio", podio(&p), vec![90, 85, 70]);\neq("originale", p, vec![40, 90, 10, 70, 85]);',
   ['Copia con `to_vec()`, poi `sort()` e `reverse()`.', '`truncate(3)` tiene i primi 3.'], start=stub([('podio(punteggi: &[i32]) -> Vec<i32>', 'punteggi.to_vec()')])),
 L('06-contains', 'Cercare: contains e position',
   """```rust
zaino.contains(&"spada")                     // true se c'è
voti.iter().position(|&x| x == 9)            // Some(posizione) oppure None
voti.iter().max()                            // Some(&massimo)
```""",
   'let v = vec![3, 9, 2, 9];\nprintln!("{} {:?}", v.contains(&9), v.iter().position(|&x| x == 9));',
   'Completa `ordinate_uniche(parole: &[&str]) -> Vec<String>`: senza doppioni (con `contains`), in ordine alfabetico.',
   'fn ordinate_uniche(parole: &[&str]) -> Vec<String> {\n    let mut r: Vec<String> = Vec::new();\n    for p in parole {\n        let s = p.to_string();\n        if !r.contains(&s) {\n            r.push(s);\n        }\n    }\n    r.sort();\n    r\n}\n',
   'eq("uniche", ordinate_uniche(&["mappa", "corda", "mappa", "arco"]), vec!["arco".to_string(), "corda".to_string(), "mappa".to_string()]);',
   ['Aggiungi solo se `!r.contains(&s)`.', 'Alla fine `r.sort()`.'], start=stub([('ordinate_uniche(parole: &[&str]) -> Vec<String>', 'Vec::new()')])),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Scrivi `media(v: &[i32]) -> f64` (0 se vuoto).', 'eq("media", media(&[6, 7, 8, 10]), 7.75);\neq("vuoto", media(&[]), 0.0);', ['`v.is_empty()`', 'Somma e dividi con `as f64`.']),
   ('Aggiungi `conta(v: &[i32], x: i32) -> usize`.', 'eq("tre 1", conta(&[1, 3, 1, 1], 1), 3);\neq("nessuno", conta(&[2], 9), 0);', ['Un ciclo e un contatore.', '`for &n in v`']),
   ('Aggiungi `unisci_ordinate(a: &[i32], b: &[i32]) -> Vec<i32>`: tutti gli elementi, ordinati.', 'eq("unite", unisci_ordinate(&[5, 1], &[3, 9]), vec![1, 3, 5, 9]);', ['`let mut r = a.to_vec(); r.extend_from_slice(b);`', 'Poi `r.sort()`.']),
 ], 'fn media(v: &[i32]) -> f64 {\n    if v.is_empty() {\n        return 0.0;\n    }\n    let mut s = 0;\n    for x in v {\n        s += x;\n    }\n    s as f64 / v.len() as f64\n}\n\nfn conta(v: &[i32], x: i32) -> usize {\n    let mut c = 0;\n    for &n in v {\n        if n == x {\n            c += 1;\n        }\n    }\n    c\n}\n\nfn unisci_ordinate(a: &[i32], b: &[i32]) -> Vec<i32> {\n    let mut r = a.to_vec();\n    r.extend_from_slice(b);\n    r.sort();\n    r\n}\n', SCRIVI))

# ------------------------------------------------------------ 7
sec('Mappe e insiemi', 'HashMap, get e Option, contare con entry, BTreeMap, HashSet', [
 L('01-hashmap', 'Dizionari: HashMap',
   """Una `HashMap` associa chiavi e valori. Va importata con `use`:

```rust
use std::collections::HashMap;

let mut prezzi = HashMap::new();
prezzi.insert("spada", 50);
prezzi.insert("arco", 30);
prezzi.len()                // 2
prezzi.contains_key("arco") // true
prezzi.remove("arco");
```""",
   'use std::collections::HashMap;\n\nfn main() {\n    let mut c = HashMap::new();\n    c.insert("Italia", "Roma");\n    println!("{}", c["Italia"]);\n}',
   'Completa `drago() -> HashMap<String, i32>`: `"vita"` → 100 e `"forza"` → 12, porta la vita a 70, aggiungi `"livello"` → 5.',
   HM + 'fn drago() -> HashMap<String, i32> {\n    let mut d = HashMap::new();\n    d.insert("vita".to_string(), 100);\n    d.insert("forza".to_string(), 12);\n    d.insert("vita".to_string(), 70);\n    d.insert("livello".to_string(), 5);\n    d\n}\n',
   'let d = drago();\neq("vita", d["vita"], 70);\neq("forza", d["forza"], 12);\neq("livello", d["livello"], 5);\neq("chiavi", d.len(), 3);',
   ['`insert` aggiunge o sostituisce.', 'Le chiavi sono `String`: usa `"vita".to_string()`.'], start=stub([('drago() -> HashMap<String, i32>', 'HashMap::new()')], HM)),
 L('02-get', 'Chiavi che mancano: get',
   """`mappa["chiave"]` **va in errore** se la chiave non c'è. `get` invece restituisce un `Option`: `Some(&valore)` oppure `None`.

```rust
match prezzi.get("scudo") {
    Some(p) => println!("costa {p}"),
    None => println!("non c'è"),
}
prezzi.get("scudo").copied().unwrap_or(0)   // 0 se manca
```""",
   'use std::collections::HashMap;\n\nfn main() {\n    let p = HashMap::from([("mela", 1)]);\n    println!("{:?} {:?}", p.get("mela"), p.get("pera"));\n}',
   'Completa `prezzo(listino: &HashMap<&str, i32>, oggetto: &str) -> i32`: il prezzo oppure -1.',
   HM + 'fn prezzo(listino: &HashMap<&str, i32>, oggetto: &str) -> i32 {\n    match listino.get(oggetto) {\n        Some(p) => *p,\n        None => -1,\n    }\n}\n',
   'let l = HashMap::from([("spada", 50), ("sasso", 0)]);\neq("presente", prezzo(&l, "spada"), 50);\neq("gratis", prezzo(&l, "sasso"), 0);\neq("assente", prezzo(&l, "arco"), -1);',
   ['`match listino.get(oggetto) { Some(p) => *p, None => -1 }`', 'Oppure `.copied().unwrap_or(-1)`.'], start=stub([('prezzo(listino: &HashMap<&str, i32>, oggetto: &str) -> i32', 'listino[oggetto]')], HM)),
 L('03-entry', 'Contare con entry',
   """`entry(chiave).or_insert(0)` restituisce il valore (creandolo a 0 se manca) e permette di modificarlo:

```rust
let mut c = HashMap::new();
for p in parole {
    *c.entry(p).or_insert(0) += 1;
}
```""",
   'use std::collections::HashMap;\n\nfn main() {\n    let mut c = HashMap::new();\n    for l in "mamma".chars() {\n        *c.entry(l).or_insert(0) += 1;\n    }\n    println!("{}", c[&\'m\']);\n}',
   'Completa `conta_parole(frase: &str) -> HashMap<String, i32>`: parola (minuscola) → quante volte compare.',
   HM + 'fn conta_parole(frase: &str) -> HashMap<String, i32> {\n    let mut c = HashMap::new();\n    for p in frase.to_lowercase().split_whitespace() {\n        *c.entry(p.to_string()).or_insert(0) += 1;\n    }\n    c\n}\n',
   'let c = conta_parole("Il gatto e il topo");\neq("il", c["il"], 2);\neq("gatto", c["gatto"], 1);\neq("parole diverse", c.len(), 4);',
   ['`for p in frase.to_lowercase().split_whitespace()`', '`*c.entry(p.to_string()).or_insert(0) += 1;`'], start=stub([('conta_parole(frase: &str) -> HashMap<String, i32>', 'HashMap::new()')], HM)),
 L('04-btreemap', 'Mappe ordinate: BTreeMap',
   """Una `HashMap` non ha un ordine preciso. Una `BTreeMap` tiene le chiavi **ordinate**. Si scorrono entrambe con `for (chiave, valore) in &mappa`:

```rust
use std::collections::BTreeMap;

let voti = BTreeMap::from([("Zoe", 7), ("Ada", 9)]);
for (nome, voto) in &voti {
    println!("{nome}: {voto}");   // Ada prima di Zoe
}
```""",
   'use std::collections::BTreeMap;\n\nfn main() {\n    let m = BTreeMap::from([("b", 2), ("a", 1)]);\n    println!("{:?}", m);\n}',
   'Completa `promossi(voti: &HashMap<&str, i32>) -> Vec<String>`: i nomi con voto almeno 6, in ordine alfabetico (copia la mappa in una `BTreeMap`).',
   'use std::collections::{BTreeMap, HashMap};\n\nfn promossi(voti: &HashMap<&str, i32>) -> Vec<String> {\n    let ordinati: BTreeMap<&str, i32> = voti.iter().map(|(k, v)| (*k, *v)).collect();\n    let mut r = Vec::new();\n    for (nome, voto) in &ordinati {\n        if *voto >= 6 {\n            r.push(nome.to_string());\n        }\n    }\n    r\n}\n',
   'let v = HashMap::from([("Zoe", 7), ("Bob", 5), ("Ada", 6), ("Cid", 10)]);\neq("promossi", promossi(&v), vec!["Ada".to_string(), "Cid".to_string(), "Zoe".to_string()]);',
   ['`voti.iter().map(|(k, v)| (*k, *v)).collect()` in una `BTreeMap`.', 'Poi scorrila: le chiavi sono già in ordine.'], start='use std::collections::{BTreeMap, HashMap};\n\n' + stub([('promossi(voti: &HashMap<&str, i32>) -> Vec<String>', 'Vec::new()')])),
 L('05-hashset', 'Insiemi: HashSet',
   """Un `HashSet` non ha doppioni:

```rust
use std::collections::HashSet;

let mut visti = HashSet::new();
visti.insert("a");      // true
visti.insert("a");      // false: c'era già
visti.contains("a")     // true
```""",
   'use std::collections::HashSet;\n\nfn main() {\n    let l: HashSet<char> = "mamma".chars().collect();\n    println!("{}", l.len());\n}',
   'Completa `primo_ripetuto(v: &[&str]) -> Option<String>`: il primo elemento che compare per la seconda volta, oppure `None`.',
   'use std::collections::HashSet;\n\nfn primo_ripetuto(v: &[&str]) -> Option<String> {\n    let mut visti = HashSet::new();\n    for x in v {\n        if !visti.insert(*x) {\n            return Some(x.to_string());\n        }\n    }\n    None\n}\n',
   'eq("ripetuto", primo_ripetuto(&["a", "b", "c", "b", "a"]), Some("b".to_string()));\neq("nessuno", primo_ripetuto(&["x", "y"]), None);',
   ['`visti.insert(*x)` restituisce `false` se c\'era già!', '`Some(x.to_string())` oppure `None`.'], start='use std::collections::HashSet;\n\n' + stub([('primo_ripetuto(v: &[&str]) -> Option<String>', 'None')])),
], B('Boss: il bibliotecario oscuro', 'Il bibliotecario archivia tutto in mappe.', [
   ('Scrivi `per_iniziale(nomi: &[&str]) -> HashMap<char, Vec<String>>` (nell\'ordine originale).', "let g = per_iniziale(&[\"Ada\", \"Bob\", \"Alan\"]);\neq(\"A\", g[&'A'].clone(), vec![\"Ada\".to_string(), \"Alan\".to_string()]);\neq(\"B\", g[&'B'].clone(), vec![\"Bob\".to_string()]);", ['`n.chars().next().unwrap()` è l\'iniziale.', '`g.entry(c).or_insert(Vec::new()).push(n.to_string());`']),
   ('Aggiungi `piu_frequente(v: &[&str]) -> Option<String>` (a parità, il primo in ordine alfabetico).', 'eq("frequente", piu_frequente(&["b", "a", "b", "a", "c"]), Some("a".to_string()));\neq("vuoto", piu_frequente(&[]), None);', ['Conta in una `BTreeMap` (già ordinata).', 'Aggiorna solo se il conteggio è strettamente maggiore.']),
   ('Aggiungi `mancanti(richiesti: &[&str], posseduti: &[&str]) -> Vec<String>`: i richiesti non posseduti, ordinati e senza doppioni.', 'eq("mancanti", mancanti(&["mappa", "corda", "torcia", "mappa"], &["corda"]), vec!["mappa".to_string(), "torcia".to_string()]);', ['Un `BTreeSet` tiene ordine e niente doppioni.', 'Inserisci solo se `!posseduti.contains(x)`.']),
 ], 'use std::collections::{BTreeMap, BTreeSet, HashMap};\n\nfn per_iniziale(nomi: &[&str]) -> HashMap<char, Vec<String>> {\n    let mut g = HashMap::new();\n    for n in nomi {\n        let c = n.chars().next().unwrap();\n        g.entry(c).or_insert(Vec::new()).push(n.to_string());\n    }\n    g\n}\n\nfn piu_frequente(v: &[&str]) -> Option<String> {\n    let mut c = BTreeMap::new();\n    for x in v {\n        *c.entry(*x).or_insert(0) += 1;\n    }\n    let mut best = None;\n    let mut n = 0;\n    for (k, conta) in &c {\n        if *conta > n {\n            best = Some(k.to_string());\n            n = *conta;\n        }\n    }\n    best\n}\n\nfn mancanti(richiesti: &[&str], posseduti: &[&str]) -> Vec<String> {\n    let mut s = BTreeSet::new();\n    for x in richiesti {\n        if !posseduti.contains(x) {\n            s.insert(x.to_string());\n        }\n    }\n    s.into_iter().collect()\n}\n',
   'use std::collections::{BTreeMap, BTreeSet, HashMap};\n\n// scrivi qui le funzioni\n'))

# ------------------------------------------------------------ 8
sec('Struct', 'struct, impl e new, metodi &self, metodi &mut self, Display, derive', [
 L('01-struct', 'Struct',
   """Una `struct` raggruppa dati con un nome. Si crea indicando tutti i campi:

```rust
struct Eroe {
    nome: String,
    vita: i32,
}
let mut ada = Eroe { nome: String::from("Ada"), vita: 100 };
ada.vita -= 10;
```""",
   'struct Punto {\n    x: i32,\n    y: i32,\n}\n\nfn main() {\n    let p = Punto { x: 3, y: 4 };\n    println!("{}", p.x + p.y);\n}',
   'Crea la `struct Pozione` con `nome: String`, `potenza: i32` e `usata: bool`, e la funzione `crea_pozione(nome: &str, potenza: i32) -> Pozione` (non usata).',
   'struct Pozione {\n    nome: String,\n    potenza: i32,\n    usata: bool,\n}\n\nfn crea_pozione(nome: &str, potenza: i32) -> Pozione {\n    Pozione {\n        nome: nome.to_string(),\n        potenza,\n        usata: false,\n    }\n}\n',
   'let mut p = crea_pozione("cura", 20);\neq("nome", p.nome.clone(), "cura".to_string());\neq("potenza", p.potenza, 20);\neq("non usata", p.usata, false);\np.usata = true;\neq("usata", p.usata, true);',
   ['`Pozione { nome: nome.to_string(), potenza, usata: false }`', '`potenza` da solo vale `potenza: potenza`.'], start='// scrivi qui la struct e la funzione\n'),
 L('02-impl', 'Metodi: impl e new',
   """I metodi si scrivono in un blocco `impl`. Per convenzione il costruttore si chiama `new` e si chiama con `Tipo::new(...)`; i metodi che leggono ricevono `&self`:

```rust
struct Rettangolo { base: i32, altezza: i32 }

impl Rettangolo {
    fn new(base: i32, altezza: i32) -> Self {
        Rettangolo { base, altezza }
    }
    fn area(&self) -> i32 {
        self.base * self.altezza
    }
}
Rettangolo::new(3, 4).area()   // 12
```""",
   'struct Moneta { valore: i32 }\n\nimpl Moneta {\n    fn doppio(&self) -> i32 { self.valore * 2 }\n}',
   'Crea la `struct Rettangolo` con `new`, `area`, `perimetro` e `quadrato`.',
   'struct Rettangolo {\n    base: i32,\n    altezza: i32,\n}\n\nimpl Rettangolo {\n    fn new(base: i32, altezza: i32) -> Self {\n        Rettangolo { base, altezza }\n    }\n\n    fn area(&self) -> i32 {\n        self.base * self.altezza\n    }\n\n    fn perimetro(&self) -> i32 {\n        2 * (self.base + self.altezza)\n    }\n\n    fn quadrato(&self) -> bool {\n        self.base == self.altezza\n    }\n}\n',
   'let r = Rettangolo::new(3, 4);\neq("area", r.area(), 12);\neq("perimetro", r.perimetro(), 14);\neq("non quadrato", r.quadrato(), false);\neq("quadrato", Rettangolo::new(2, 2).quadrato(), true);',
   ['`impl Rettangolo { fn new(...) -> Self { ... } }`', 'Nei metodi si usa `self.base`.'], start='// scrivi qui la struct Rettangolo e il suo impl\n'),
 L('03-mut-self', 'Metodi che modificano: &mut self',
   """Un metodo che cambia l'oggetto riceve `&mut self`, e l'oggetto deve essere `let mut`:

```rust
impl Conto {
    fn deposita(&mut self, x: i32) {
        self.saldo += x;
    }
}
let mut c = Conto::new();
c.deposita(10);
```""",
   'struct Contatore { n: i32 }\n\nimpl Contatore {\n    fn incrementa(&mut self) { self.n += 1; }\n}',
   'Crea la `struct Eroe` (`nome: String`, `vita: i32`) con `new(nome: &str)` (vita 100), `vita(&self) -> i32`, `colpito(&mut self, danno: i32)` (minimo 0) e `cura(&mut self, n: i32)` (massimo 100).',
   'struct Eroe {\n    nome: String,\n    vita: i32,\n}\n\nimpl Eroe {\n    fn new(nome: &str) -> Self {\n        Eroe { nome: nome.to_string(), vita: 100 }\n    }\n\n    fn vita(&self) -> i32 {\n        self.vita\n    }\n\n    fn colpito(&mut self, danno: i32) {\n        self.vita = (self.vita - danno).max(0);\n    }\n\n    fn cura(&mut self, n: i32) {\n        self.vita = (self.vita + n).min(100);\n    }\n}\n',
   'let mut e = Eroe::new("Ada");\ne.colpito(30);\neq("colpo", e.vita(), 70);\ne.cura(50);\neq("massimo 100", e.vita(), 100);\ne.colpito(500);\neq("minimo 0", e.vita(), 0);',
   ['`fn colpito(&mut self, danno: i32)`', '`.max(0)` e `.min(100)` tengono i limiti.'], start='// scrivi qui la struct Eroe e il suo impl\n'),
 L('04-display', 'Stampare: il tratto Display',
   """Per poter stampare un tuo tipo con `{}` si implementa il **tratto** `Display`:

```rust
use std::fmt;

impl fmt::Display for Oro {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{} oro", self.n)
    }
}
println!("{}", Oro { n: 5 });   // 5 oro
```

Così funziona anche `.to_string()`.""",
   'use std::fmt;\n\nstruct Gemma { colore: String }\n\nimpl fmt::Display for Gemma {\n    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {\n        write!(f, "gemma {}", self.colore)\n    }\n}',
   'Crea la `struct Mostro` (`nome: String`, `livello: i32`) e implementa `Display` in modo che stampi ad esempio `Slime (lv 3)`.',
   'use std::fmt;\n\nstruct Mostro {\n    nome: String,\n    livello: i32,\n}\n\nimpl fmt::Display for Mostro {\n    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {\n        write!(f, "{} (lv {})", self.nome, self.livello)\n    }\n}\n',
   'let m = Mostro { nome: "Slime".to_string(), livello: 3 };\neq("to_string", m.to_string(), "Slime (lv 3)".to_string());\neq("format", format!("{}", Mostro { nome: "Topo".to_string(), livello: 1 }), "Topo (lv 1)".to_string());',
   ['`impl fmt::Display for Mostro { fn fmt(...) ... }`', '`write!(f, "{} (lv {})", self.nome, self.livello)`'], start='use std::fmt;\n\n// scrivi qui la struct Mostro e Display\n'),
 L('05-derive', 'Comportamenti automatici: derive',
   """Con `#[derive(...)]` Rust scrive da solo alcuni tratti comuni:

- `Debug`: stampa con `{:?}`
- `Clone`: permette `.clone()`
- `PartialEq`: permette `==`

```rust
#[derive(Debug, Clone, PartialEq)]
struct Punto { x: i32, y: i32 }

Punto { x: 1, y: 2 } == Punto { x: 1, y: 2 }   // true
```""",
   '#[derive(Debug)]\nstruct Punto { x: i32, y: i32 }\n\nfn main() {\n    println!("{:?}", Punto { x: 1, y: 2 });\n}',
   'Crea la struct `Oggetto` (`nome: String`, `prezzo: i32`, `quantita: i32`) con `#[derive(Debug, Clone, PartialEq)]` e il metodo `totale(&self) -> i32`.',
   '#[derive(Debug, Clone, PartialEq)]\nstruct Oggetto {\n    nome: String,\n    prezzo: i32,\n    quantita: i32,\n}\n\nimpl Oggetto {\n    fn totale(&self) -> i32 {\n        self.prezzo * self.quantita\n    }\n}\n',
   'let o = Oggetto { nome: "pozione".to_string(), prezzo: 5, quantita: 3 };\neq("totale", o.totale(), 15);\nlet mut copia = o.clone();\neq("uguali", copia.clone(), o.clone());\ncopia.quantita = 10;\neq("copia indipendente", copia.totale() + o.totale(), 65);',
   ['`#[derive(Debug, Clone, PartialEq)]` sopra la struct.', 'Il metodo va in un `impl`.'], start='// scrivi qui la struct Oggetto\n'),
 L('06-associate', 'Funzioni e costanti associate',
   """In un `impl` si possono mettere anche **costanti** e funzioni **senza** `self` (associate al tipo, come `new`). Si usano con `Tipo::nome`:

```rust
impl Eroe {
    const VITA_MASSIMA: i32 = 100;
    fn mago(nome: &str) -> Self { ... }
}
Eroe::VITA_MASSIMA
```""",
   'struct Dado;\n\nimpl Dado {\n    const FACCE: u32 = 6;\n}',
   'Crea la struct `Colore` (`r`, `g`, `b`: `u8`) con `#[derive(Debug, PartialEq)]`, la costante `Colore::NERO` e la funzione associata `grigio(livello: u8) -> Colore` (tre valori uguali).',
   '#[derive(Debug, PartialEq)]\nstruct Colore {\n    r: u8,\n    g: u8,\n    b: u8,\n}\n\nimpl Colore {\n    const NERO: Colore = Colore { r: 0, g: 0, b: 0 };\n\n    fn grigio(livello: u8) -> Colore {\n        Colore { r: livello, g: livello, b: livello }\n    }\n}\n',
   'eq("nero", Colore::NERO, Colore { r: 0, g: 0, b: 0 });\neq("grigio", Colore::grigio(128), Colore { r: 128, g: 128, b: 128 });',
   ['`const NERO: Colore = Colore { r: 0, g: 0, b: 0 };` dentro `impl`.', '`fn grigio(livello: u8) -> Colore` senza `self`.'], start='// scrivi qui la struct Colore e il suo impl\n'),
], B('Boss: l\'arena delle struct', 'Nell\'arena combattono struct.', [
   ('Crea la struct `Combattente` (`nome: String`, `vita: i32`, `forza: i32`) con `new(nome: &str, vita: i32, forza: i32)`, `vivo(&self) -> bool` e `subisci(&mut self, d: i32)` (vita minima 0).', 'let mut c = Combattente::new("A", 30, 10);\nc.subisci(12);\neq("vita", c.vita, 18);\nc.subisci(100);\neq("minimo 0", c.vita, 0);\neq("sconfitto", c.vivo(), false);', ['`impl Combattente { fn new(...) -> Self { ... } }`', '`self.vita = (self.vita - d).max(0);`']),
   ('Aggiungi `colpisci(&self, altro: &mut Combattente)` e implementa `Display` → `"A: 30 PV"`.', 'let a = Combattente::new("A", 30, 10);\nlet mut b = Combattente::new("B", 15, 4);\na.colpisci(&mut b);\neq("colpo", b.vita, 5);\neq("display", a.to_string(), "A: 30 PV".to_string());', ['`altro.subisci(self.forza);`', '`impl fmt::Display for Combattente`']),
   ('Scrivi `duello(mut a: Combattente, mut b: Combattente) -> String`: colpiscono a turno (prima a) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", duello(Combattente::new("Ada", 20, 8), Combattente::new("Bob", 30, 5)), "Ada".to_string());', ['`while a.vivo() && b.vivo()`', 'b risponde solo se è vivo.']),
 ], 'use std::fmt;\n\nstruct Combattente {\n    nome: String,\n    vita: i32,\n    forza: i32,\n}\n\nimpl Combattente {\n    fn new(nome: &str, vita: i32, forza: i32) -> Self {\n        Combattente { nome: nome.to_string(), vita, forza }\n    }\n\n    fn vivo(&self) -> bool {\n        self.vita > 0\n    }\n\n    fn subisci(&mut self, d: i32) {\n        self.vita = (self.vita - d).max(0);\n    }\n\n    fn colpisci(&self, altro: &mut Combattente) {\n        altro.subisci(self.forza);\n    }\n}\n\nimpl fmt::Display for Combattente {\n    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {\n        write!(f, "{}: {} PV", self.nome, self.vita)\n    }\n}\n\nfn duello(mut a: Combattente, mut b: Combattente) -> String {\n    while a.vivo() && b.vivo() {\n        a.colpisci(&mut b);\n        if b.vivo() {\n            b.colpisci(&mut a);\n        }\n    }\n    if a.vivo() { a.nome } else { b.nome }\n}\n',
   'use std::fmt;\n\n// scrivi qui la struct Combattente e la funzione duello\n'))

# ------------------------------------------------------------ 9
sec('Enum, Option e Result', 'enum con dati, Option, Result, l\'operatore ?, tratti, tratti con metodi predefiniti', [
 L('01-enum', 'Enum con dati',
   """Un `enum` elenca dei casi (*varianti*), e ognuno può **portare dei dati**. `match` li separa ed estrae i valori:

```rust
enum Mossa {
    Attacco(i32),
    Cura { punti: i32 },
    Fuga,
}

match m {
    Mossa::Attacco(d) => ...,
    Mossa::Cura { punti } => ...,
    Mossa::Fuga => ...,
}
```""",
   '#[derive(Debug)]\nenum Direzione { Nord, Est, Sud, Ovest }\n\nfn main() {\n    println!("{:?}", Direzione::Est);\n}',
   'Dato `enum Mossa`, scrivi `applica(vita: i32, m: Mossa) -> i32`: l\'attacco toglie il danno, la cura aggiunge i punti, la fuga lascia la vita com\'è.',
   'enum Mossa {\n    Attacco(i32),\n    Cura { punti: i32 },\n    Fuga,\n}\n\nfn applica(vita: i32, m: Mossa) -> i32 {\n    match m {\n        Mossa::Attacco(d) => vita - d,\n        Mossa::Cura { punti } => vita + punti,\n        Mossa::Fuga => vita,\n    }\n}\n',
   'eq("attacco", applica(50, Mossa::Attacco(12)), 38);\neq("cura", applica(50, Mossa::Cura { punti: 5 }), 55);\neq("fuga", applica(50, Mossa::Fuga), 50);',
   ['`Mossa::Attacco(d) => vita - d,`', 'Il `match` deve coprire tutte le varianti.'],
   start='enum Mossa {\n    Attacco(i32),\n    Cura { punti: i32 },\n    Fuga,\n}\n\n// scrivi qui la funzione applica\n'),
 L('02-option', 'Forse un valore: Option',
   """Rust non ha `null`: un valore che può mancare è un `Option`, che vale `Some(valore)` oppure `None`.

```rust
fn dimezza(n: i32) -> Option<i32> {
    if n % 2 == 0 { Some(n / 2) } else { None }
}
if let Some(x) = dimezza(8) { println!("{x}"); }
dimezza(7).unwrap_or(0)    // 0
```""",
   'let v = vec![3, 8, 5];\nprintln!("{:?} {:?}", v.first(), v.get(9));',
   'Scrivi `primo_pari(v: &[i32]) -> Option<i32>` (il primo pari, `None` se non c\'è) e `doppio_del_primo_pari(v: &[i32]) -> i32` (il doppio del primo pari, 0 se non c\'è) usando `match` o `if let`.',
   'fn primo_pari(v: &[i32]) -> Option<i32> {\n    for &x in v {\n        if x % 2 == 0 {\n            return Some(x);\n        }\n    }\n    None\n}\n\nfn doppio_del_primo_pari(v: &[i32]) -> i32 {\n    match primo_pari(v) {\n        Some(x) => x * 2,\n        None => 0,\n    }\n}\n',
   'eq("trovato", primo_pari(&[3, 8, 4]), Some(8));\neq("nessuno", primo_pari(&[1, 3]), None);\neq("doppio", doppio_del_primo_pari(&[1, 6]), 12);\neq("doppio zero", doppio_del_primo_pari(&[1]), 0);',
   ['`return Some(x);` dentro il ciclo, `None` alla fine.', '`match primo_pari(v) { Some(x) => x * 2, None => 0 }`'], start=stub([('primo_pari(v: &[i32]) -> Option<i32>', 'Some(0)'), ('doppio_del_primo_pari(v: &[i32]) -> i32', '-1')])),
 L('03-result', 'Può fallire: Result',
   """Un'operazione che può **fallire** restituisce un `Result`: `Ok(valore)` se va bene, `Err(errore)` se no.

```rust
fn preleva(saldo: i32, x: i32) -> Result<i32, String> {
    if x > saldo {
        Err(String::from("saldo insufficiente"))
    } else {
        Ok(saldo - x)
    }
}
match preleva(10, 50) {
    Ok(s) => println!("resta {s}"),
    Err(e) => println!("errore: {e}"),
}
```""",
   'let r: Result<i32, _> = "42".parse::<i32>();\nprintln!("{:?}", r);',
   'Scrivi `eta_valida(testo: &str) -> Result<u32, String>`: `Ok(n)` se il testo è un numero tra 0 e 130; altrimenti `Err("non è un numero")` o `Err("fuori intervallo")`.',
   'fn eta_valida(testo: &str) -> Result<u32, String> {\n    match testo.parse::<u32>() {\n        Ok(n) if n <= 130 => Ok(n),\n        Ok(_) => Err("fuori intervallo".to_string()),\n        Err(_) => Err("non è un numero".to_string()),\n    }\n}\n',
   'eq("valida", eta_valida("42"), Ok(42));\neq("testo", eta_valida("ciao"), Err("non è un numero".to_string()));\neq("troppo", eta_valida("200"), Err("fuori intervallo".to_string()));',
   ['`match testo.parse::<u32>() { ... }`', 'Un caso con condizione: `Ok(n) if n <= 130 => Ok(n),`'], start=stub([('eta_valida(testo: &str) -> Result<u32, String>', 'Ok(0)')])),
 L('04-questione', 'Passare l\'errore: l\'operatore ?',
   """Dentro una funzione che restituisce `Result`, l'operatore `?` dopo un'operazione fa così: se è `Ok`, prende il valore; se è `Err`, **restituisce subito** quell'errore.

```rust
fn somma_testi(a: &str, b: &str) -> Result<i32, std::num::ParseIntError> {
    let x = a.parse::<i32>()?;
    let y = b.parse::<i32>()?;
    Ok(x + y)
}
```""",
   'fn doppio(s: &str) -> Result<i32, std::num::ParseIntError> {\n    let n: i32 = s.parse()?;\n    Ok(n * 2)\n}',
   'Scrivi `area_da_testo(testo: &str) -> Result<i32, String>`: il testo è come `"3x4"`; restituisci l\'area. Usa `?` con `ok_or("formato errato")` per lo `split_once(\'x\')` e `map_err(|_| "numero errato")` per i `parse`.',
   "fn area_da_testo(testo: &str) -> Result<i32, String> {\n    let (a, b) = testo.split_once('x').ok_or(\"formato errato\")?;\n    let base: i32 = a.parse().map_err(|_| \"numero errato\")?;\n    let altezza: i32 = b.parse().map_err(|_| \"numero errato\")?;\n    Ok(base * altezza)\n}\n",
   'eq("3x4", area_da_testo("3x4"), Ok(12));\neq("senza x", area_da_testo("34"), Err("formato errato".to_string()));\neq("non numero", area_da_testo("ax4"), Err("numero errato".to_string()));',
   ["`testo.split_once('x')` dà un `Option<(&str, &str)>`.", '`ok_or(...)?` e `map_err(...)?` trasformano e passano l\'errore.'], start=stub([('area_da_testo(testo: &str) -> Result<i32, String>', 'Ok(0)')])),
 L('05-tratti', 'Tratti',
   """Un **tratto** (*trait*) elenca dei metodi che un tipo promette di avere, come le interfacce di altri linguaggi:

```rust
trait Forma {
    fn area(&self) -> f64;
}
struct Quadrato { lato: f64 }
impl Forma for Quadrato {
    fn area(&self) -> f64 { self.lato * self.lato }
}
```

Una funzione può accettare **qualsiasi** tipo che lo implementa con `&dyn Forma` (o `&impl Forma`).""",
   'trait Saluto {\n    fn ciao(&self) -> String;\n}\n\nstruct Gatto;\n\nimpl Saluto for Gatto {\n    fn ciao(&self) -> String { "miao".to_string() }\n}',
   'Crea il tratto `Forma` con `area(&self) -> f64`, le struct `Cerchio { r: f64 }` (area `3.0 * r * r`) e `Rett { b: f64, h: f64 }`, e la funzione `area_totale(forme: &[&dyn Forma]) -> f64`.',
   'trait Forma {\n    fn area(&self) -> f64;\n}\n\nstruct Cerchio {\n    r: f64,\n}\n\nstruct Rett {\n    b: f64,\n    h: f64,\n}\n\nimpl Forma for Cerchio {\n    fn area(&self) -> f64 {\n        3.0 * self.r * self.r\n    }\n}\n\nimpl Forma for Rett {\n    fn area(&self) -> f64 {\n        self.b * self.h\n    }\n}\n\nfn area_totale(forme: &[&dyn Forma]) -> f64 {\n    let mut t = 0.0;\n    for f in forme {\n        t += f.area();\n    }\n    t\n}\n',
   'eq("cerchio", Cerchio { r: 10.0 }.area(), 300.0);\neq("totale", area_totale(&[&Cerchio { r: 10.0 }, &Rett { b: 2.0, h: 3.0 }]), 306.0);\neq("vuoto", area_totale(&[]), 0.0);',
   ['`trait Forma { fn area(&self) -> f64; }`', '`impl Forma for Cerchio { ... }`'], start='// scrivi qui il tratto, le struct e area_totale\n'),
 L('06-tratti-default', 'Metodi predefiniti nei tratti',
   """Un tratto può dare un'implementazione **predefinita** a un metodo, che può usare gli altri metodi del tratto. Chi lo implementa può tenerla o sostituirla:

```rust
trait Animale {
    fn nome(&self) -> String;
    fn verso(&self) -> String;
    fn presentati(&self) -> String {
        format!("{} fa {}", self.nome(), self.verso())
    }
}
```""",
   'trait Saluta {\n    fn nome(&self) -> String;\n    fn ciao(&self) -> String {\n        format!("Ciao da {}", self.nome())\n    }\n}',
   'Crea il tratto `Animale` come nell\'esempio (con `presentati` predefinito) e le struct `Gatto` e `Cane` con il campo `nome: String`, che fanno `"miao"` e `"bau"`.',
   'trait Animale {\n    fn nome(&self) -> String;\n    fn verso(&self) -> String;\n    fn presentati(&self) -> String {\n        format!("{} fa {}", self.nome(), self.verso())\n    }\n}\n\nstruct Gatto {\n    nome: String,\n}\n\nstruct Cane {\n    nome: String,\n}\n\nimpl Animale for Gatto {\n    fn nome(&self) -> String {\n        self.nome.clone()\n    }\n    fn verso(&self) -> String {\n        "miao".to_string()\n    }\n}\n\nimpl Animale for Cane {\n    fn nome(&self) -> String {\n        self.nome.clone()\n    }\n    fn verso(&self) -> String {\n        "bau".to_string()\n    }\n}\n',
   'eq("gatto", Gatto { nome: "Micio".to_string() }.presentati(), "Micio fa miao".to_string());\nlet a: &dyn Animale = &Cane { nome: "Fido".to_string() };\neq("cane", a.presentati(), "Fido fa bau".to_string());',
   ['`presentati` ha un corpo dentro il tratto.', 'Le struct implementano solo `nome` e `verso`.'], start='// scrivi qui il tratto Animale e le struct\n'),
], B('Boss: lo zoo dei tratti', 'Nello zoo ogni animale fa a modo suo.', [
   ('Crea `enum Specie { Gatto, Cane }` e la funzione `verso(s: &Specie) -> &\'static str` (`"miao"` o `"bau"`).', 'eq("gatto", verso(&Specie::Gatto), "miao");\neq("cane", verso(&Specie::Cane), "bau");', ['`match s { Specie::Gatto => "miao", ... }`', 'Ricorda le virgole tra i casi.']),
   ('Aggiungi `crea(tipo: &str) -> Result<Specie, String>`: `"gatto"` o `"cane"`, altrimenti `Err("sconosciuto: TIPO")`.', 'eq("gatto", crea("gatto").map(|s| verso(&s)), Ok("miao"));\neq("pesce", crea("pesce").map(|s| verso(&s)), Err("sconosciuto: pesce".to_string()));', ['`match tipo { "gatto" => Ok(Specie::Gatto), ... }`', '`_ => Err(format!("sconosciuto: {tipo}"))`']),
   ('Aggiungi `coro(tipi: &[&str]) -> Result<String, String>`: i versi uniti da spazi; al primo tipo sconosciuto restituisci l\'errore usando `?`.', 'eq("coro", coro(&["gatto", "cane", "gatto"]), Ok("miao bau miao".to_string()));\neq("errore", coro(&["cane", "drago"]), Err("sconosciuto: drago".to_string()));', ['`let s = crea(t)?;` nel ciclo.', 'Raccogli i versi in un `Vec` e poi `join(" ")`.']),
 ], "enum Specie {\n    Gatto,\n    Cane,\n}\n\nfn verso(s: &Specie) -> &'static str {\n    match s {\n        Specie::Gatto => \"miao\",\n        Specie::Cane => \"bau\",\n    }\n}\n\nfn crea(tipo: &str) -> Result<Specie, String> {\n    match tipo {\n        \"gatto\" => Ok(Specie::Gatto),\n        \"cane\" => Ok(Specie::Cane),\n        _ => Err(format!(\"sconosciuto: {tipo}\")),\n    }\n}\n\nfn coro(tipi: &[&str]) -> Result<String, String> {\n    let mut v = Vec::new();\n    for t in tipi {\n        let s = crea(t)?;\n        v.push(verso(&s));\n    }\n    Ok(v.join(\" \"))\n}\n",
   '// scrivi qui l\'enum e le funzioni\n'))

# ------------------------------------------------------------ 10
sec('Iteratori e generics', 'closure, map e filter, sum e fold, sort_by, generics, max_by_key', [
 L('01-closure', 'Closure',
   """Una **closure** è una funzione scritta al volo tra `| |`; può usare le variabili intorno:

```rust
let doppio = |x: i32| x * 2;
doppio(5)    // 10
let k = 3;
let per_k = |x: i32| x * k;    // usa k

fn applica(n: i32, f: impl Fn(i32) -> i32) -> i32 { f(n) }
applica(4, |x| x + 1)          // 5
```""",
   'let quadrato = |x: i32| x * x;\nprintln!("{}", quadrato(9));',
   'Scrivi `moltiplicatore(k: i32) -> impl Fn(i32) -> i32` che restituisce una closure (serve `move`) e `applica_n_volte(x: i32, n: u32, f: impl Fn(i32) -> i32) -> i32`.',
   'fn moltiplicatore(k: i32) -> impl Fn(i32) -> i32 {\n    move |x| x * k\n}\n\nfn applica_n_volte(x: i32, n: u32, f: impl Fn(i32) -> i32) -> i32 {\n    let mut r = x;\n    for _ in 0..n {\n        r = f(r);\n    }\n    r\n}\n',
   'eq("triplo", moltiplicatore(3)(5), 15);\neq("tre volte +2", applica_n_volte(1, 3, |x| x + 2), 7);\neq("raddoppi", applica_n_volte(1, 10, moltiplicatore(2)), 1024);',
   ['`move |x| x * k` porta `k` dentro la closure.', '`for _ in 0..n { r = f(r); }`'], start=SCRIVI),
 L('02-map-filter', 'Iteratori: map e filter',
   """`.iter()` crea un **iteratore**; si concatenano trasformazioni e alla fine `.collect()` raccoglie:

```rust
let quadrati_pari: Vec<i32> = numeri.iter()
    .filter(|&&x| x % 2 == 0)    // tiene i pari
    .map(|&x| x * x)             // li trasforma
    .collect();
```

I `&` servono perché `iter()` dà dei riferimenti.""",
   'let v = vec![1, 2, 3, 4];\nlet g: Vec<i32> = v.iter().filter(|&&x| x > 2).map(|&x| x * 10).collect();\nprintln!("{:?}", g);',
   'Completa `lunghezze_lunghe(parole: &[&str]) -> Vec<usize>` (le lunghezze delle parole con più di 3 lettere) e `numeri_validi(testi: &[&str]) -> Vec<i32>` (con `filter_map` e `parse().ok()`), senza cicli.',
   'fn lunghezze_lunghe(parole: &[&str]) -> Vec<usize> {\n    parole.iter().filter(|p| p.len() > 3).map(|p| p.len()).collect()\n}\n\nfn numeri_validi(testi: &[&str]) -> Vec<i32> {\n    testi.iter().filter_map(|t| t.parse().ok()).collect()\n}\n',
   'eq("lunghe", lunghezze_lunghe(&["re", "drago", "elfo", "su"]), vec![5, 4]);\neq("validi", numeri_validi(&["3", "x", "-1", ""]), vec![3, -1]);',
   ['`.filter(|p| p.len() > 3).map(|p| p.len()).collect()`', '`filter_map(|t| t.parse().ok())`'], start=stub([('lunghezze_lunghe(parole: &[&str]) -> Vec<usize>', 'Vec::new()'), ('numeri_validi(testi: &[&str]) -> Vec<i32>', 'Vec::new()')])),
 L('03-sum-fold', 'Riassumere: sum, count, fold',
   """```rust
v.iter().sum::<i32>()                    // la somma
v.iter().filter(|&&x| x > 5).count()     // quanti
v.iter().fold(0, |acc, x| acc + x * x)   // accumula come vuoi tu
v.iter().any(|&x| x < 0)                 // almeno uno?
v.iter().all(|&x| x > 0)                 // tutti?
```""",
   'let v = vec![4, 5, 6];\nprintln!("{} {}", v.iter().sum::<i32>(), v.iter().fold(1, |a, x| a * x));',
   'Completa `somma_quadrati(v: &[i32]) -> i32` con `fold` e `tutti_positivi(v: &[i32]) -> bool` con `all`.',
   'fn somma_quadrati(v: &[i32]) -> i32 {\n    v.iter().fold(0, |acc, x| acc + x * x)\n}\n\nfn tutti_positivi(v: &[i32]) -> bool {\n    v.iter().all(|&x| x > 0)\n}\n',
   'eq("quadrati", somma_quadrati(&[1, 2, 3]), 14);\neq("vuoto", somma_quadrati(&[]), 0);\neq("positivi", tutti_positivi(&[1, 5]), true);\neq("non tutti", tutti_positivi(&[1, -5]), false);',
   ['`v.iter().fold(0, |acc, x| acc + x * x)`', '`v.iter().all(|&x| x > 0)`'], start=stub([('somma_quadrati(v: &[i32]) -> i32', '-1'), ('tutti_positivi(v: &[i32]) -> bool', 'false')])),
 L('04-sort-by', 'Ordinare a modo tuo',
   """```rust
parole.sort_by_key(|p| p.len());              // per lunghezza
punti.sort_by(|a, b| b.cmp(a));               // decrescente
parole.sort_by(|a, b| a.len().cmp(&b.len()).then(a.cmp(b)));
```

`cmp` confronta due valori; `then` decide in caso di parità.""",
   'let mut v = vec!["orco", "re", "drago"];\nv.sort_by_key(|p| p.len());\nprintln!("{:?}", v);',
   'Completa `per_lunghezza(v: &[&str]) -> Vec<String>`: ordinate per lunghezza e, a parità, alfabetiche.',
   'fn per_lunghezza(v: &[&str]) -> Vec<String> {\n    let mut r: Vec<String> = v.iter().map(|s| s.to_string()).collect();\n    r.sort_by(|a, b| a.len().cmp(&b.len()).then(a.cmp(b)));\n    r\n}\n',
   'eq("ordinate", per_lunghezza(&["orco", "re", "elfo", "su"]), vec!["re".to_string(), "su".to_string(), "elfo".to_string(), "orco".to_string()]);',
   ['Prima copia in un `Vec<String>`.', '`sort_by(|a, b| a.len().cmp(&b.len()).then(a.cmp(b)))`'], start=stub([('per_lunghezza(v: &[&str]) -> Vec<String>', 'Vec::new()')])),
 L('05-generics', 'Generics',
   """I **generics** rendono una funzione o un tipo valido per qualsiasi tipo `T`. Con i **vincoli** si chiede che `T` sappia fare qualcosa, ad esempio `PartialOrd` (si può confrontare con `<`):

```rust
fn massimo<T: PartialOrd>(a: T, b: T) -> T {
    if a > b { a } else { b }
}
massimo(3, 9)          // 9
massimo("re", "elfo")  // "re"

struct Scatola<T> { contenuto: T }
```""",
   'fn primo<T: Clone>(v: &[T]) -> Option<T> {\n    v.first().cloned()\n}',
   'Crea la struct generica `Pila<T>` con un campo `dati: Vec<T>`, e i metodi `new()`, `metti(&mut self, x: T)`, `togli(&mut self) -> Option<T>` e `quanti(&self) -> usize`.',
   'struct Pila<T> {\n    dati: Vec<T>,\n}\n\nimpl<T> Pila<T> {\n    fn new() -> Self {\n        Pila { dati: Vec::new() }\n    }\n\n    fn metti(&mut self, x: T) {\n        self.dati.push(x);\n    }\n\n    fn togli(&mut self) -> Option<T> {\n        self.dati.pop()\n    }\n\n    fn quanti(&self) -> usize {\n        self.dati.len()\n    }\n}\n',
   'let mut p = Pila::new();\np.metti(1);\np.metti(2);\np.metti(3);\neq("quanti", p.quanti(), 3);\neq("ultimo", p.togli(), Some(3));\nlet mut s: Pila<&str> = Pila::new();\ns.metti("a");\neq("str", s.togli(), Some("a"));\neq("vuota", s.togli(), None);',
   ['`impl<T> Pila<T> { ... }`', '`self.dati.pop()` toglie l\'ultimo o dà `None`.'], start='// scrivi qui la struct Pila<T> e il suo impl\n'),
 L('06-max-by-key', 'Trovare il migliore',
   """```rust
giocatori.iter().max_by_key(|g| g.punti)      // Option<&Giocatore>
giocatori.iter().min_by_key(|g| g.eta)
v.iter().position(|&x| x == 9)
v.iter().find(|&&x| x > 5)                    // Option<&i32>
```""",
   'let v = vec![3, 9, 2];\nprintln!("{:?} {:?}", v.iter().max(), v.iter().find(|&&x| x > 2));',
   'Data la struct `Eroe`, completa `piu_forte(v: &[Eroe]) -> Option<String>` (il nome di chi ha più punti) e `primo_sopra(v: &[Eroe], soglia: i32) -> Option<String>` (il nome del primo con punti oltre la soglia), con `max_by_key` e `find`.',
   'struct Eroe {\n    nome: String,\n    punti: i32,\n}\n\nfn piu_forte(v: &[Eroe]) -> Option<String> {\n    v.iter().max_by_key(|e| e.punti).map(|e| e.nome.clone())\n}\n\nfn primo_sopra(v: &[Eroe], soglia: i32) -> Option<String> {\n    v.iter().find(|e| e.punti > soglia).map(|e| e.nome.clone())\n}\n',
   'let v = vec![Eroe { nome: "Bob".to_string(), punti: 5 }, Eroe { nome: "Ada".to_string(), punti: 9 }, Eroe { nome: "Cid".to_string(), punti: 7 }];\neq("più forte", piu_forte(&v), Some("Ada".to_string()));\neq("vuoto", piu_forte(&[]), None);\neq("sopra 6", primo_sopra(&v, 6), Some("Ada".to_string()));\neq("sopra 10", primo_sopra(&v, 10), None);',
   ['`.max_by_key(|e| e.punti).map(|e| e.nome.clone())`', '`.find(|e| e.punti > soglia)`'],
   start='struct Eroe {\n    nome: String,\n    punti: i32,\n}\n\n' + stub([('piu_forte(v: &[Eroe]) -> Option<String>', 'None'), ('primo_sopra(v: &[Eroe], soglia: i32) -> Option<String>', 'None')])),
], B('Boss: il Re di Rust', 'L\'ultimo boss usa iteratori, closure e Option.', [
   ('Crea la struct `Giocatore { nome: String, punti: i32 }` con `#[derive(Clone)]` e la funzione `classifica(v: &[Giocatore]) -> Vec<String>`: i nomi per punti decrescenti (a parità, alfabetico).', 'let g = |n: &str, p: i32| Giocatore { nome: n.to_string(), punti: p };\neq("classifica", classifica(&[g("Bob", 5), g("Zoe", 9), g("Ada", 9)]), vec!["Ada".to_string(), "Zoe".to_string(), "Bob".to_string()]);', ['Copia con `v.to_vec()` e ordina con `sort_by`.', '`b.punti.cmp(&a.punti).then(a.nome.cmp(&b.nome))`']),
   ('Aggiungi `media(v: &[Giocatore]) -> Option<f64>`: `None` se vuoto.', 'let g = |n: &str, p: i32| Giocatore { nome: n.to_string(), punti: p };\neq("media", media(&[g("a", 4), g("b", 6)]), Some(5.0));\neq("vuoto", media(&[]), None);', ['`if v.is_empty() { return None; }`', 'Somma con `iter().map(|g| g.punti).sum::<i32>()`.']),
   ('Aggiungi `promossi(v: &[Giocatore], soglia: i32) -> (Vec<String>, Vec<String>)`: con `partition`, i nomi di chi ha almeno la soglia e quelli degli altri.', 'let g = |n: &str, p: i32| Giocatore { nome: n.to_string(), punti: p };\nlet (si, no) = promossi(&[g("Ada", 9), g("Bob", 3), g("Cid", 6)], 6);\neq("promossi", si, vec!["Ada".to_string(), "Cid".to_string()]);\neq("bocciati", no, vec!["Bob".to_string()]);', ['`let (a, b): (Vec<&Giocatore>, Vec<&Giocatore>) = v.iter().partition(|g| g.punti >= soglia);`', 'Poi trasforma in nomi con `map` e `collect`.']),
 ], '#[derive(Clone)]\nstruct Giocatore {\n    nome: String,\n    punti: i32,\n}\n\nfn classifica(v: &[Giocatore]) -> Vec<String> {\n    let mut c = v.to_vec();\n    c.sort_by(|a, b| b.punti.cmp(&a.punti).then(a.nome.cmp(&b.nome)));\n    c.into_iter().map(|g| g.nome).collect()\n}\n\nfn media(v: &[Giocatore]) -> Option<f64> {\n    if v.is_empty() {\n        return None;\n    }\n    let s: i32 = v.iter().map(|g| g.punti).sum();\n    Some(s as f64 / v.len() as f64)\n}\n\nfn promossi(v: &[Giocatore], soglia: i32) -> (Vec<String>, Vec<String>) {\n    let (a, b): (Vec<&Giocatore>, Vec<&Giocatore>) = v.iter().partition(|g| g.punti >= soglia);\n    (a.iter().map(|g| g.nome.clone()).collect(), b.iter().map(|g| g.nome.clone()).collect())\n}\n',
   '// scrivi qui la struct Giocatore e le funzioni\n'))
