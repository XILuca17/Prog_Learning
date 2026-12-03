# Corso di PHP: un concetto per livello. Vedi scripts/course/build.py
FENCE = 'php'
COMMENT = '<?php\n// scrivi qui'
S = []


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


def F(body):
    """Codice iniziale con una funzione da completare."""
    return '<?php\n' + body


# ------------------------------------------------------------ 1
sec('Primi passi', 'echo, testo e numeri, variabili, operazioni, interpolazione', [
 L('01-echo', 'Stampare con echo',
   """Un file PHP inizia con `<?php`. Per stampare si usa `echo`; il testo va tra virgolette e ogni istruzione finisce con `;`.

```php
<?php
echo "Ciao!\\n";
```

`\\n` dentro le virgolette doppie significa **a capo**.""",
   '<?php\necho "Benvenuto in PixelCode\\n";',
   'Stampa esattamente la riga `Ciao, mondo!`',
   '<?php\necho "Ciao, mondo!\\n";',
   'check("stampa Ciao, mondo!", trim($OUTPUT) === "Ciao, mondo!", "atteso: Ciao, mondo!");',
   ['`echo "Ciao, mondo!\\n";`', 'Attenzione a maiuscole e punteggiatura.']),
 L('02-concatenare', 'Unire testo: il punto',
   """In PHP il testo si unisce con il **punto** `.` (non con il `+`!). I numeri si scrivono senza virgolette e si possono calcolare:

```php
echo "Punti: " . (40 + 2) . "\\n";   // Punti: 42
```""",
   '<?php\necho "Oro: " . 25 * 2 . "\\n";',
   'Stampa `Risultato: 96` unendo il testo `Risultato: ` con il **calcolo** di `12 * 8`.',
   '<?php\necho "Risultato: " . (12 * 8) . "\\n";',
   'check("stampa Risultato: 96", trim($OUTPUT) === "Risultato: 96", "atteso: Risultato: 96");\ncheck("calcolato", !str_contains(file_get_contents(__DIR__ . "/main.php"), "96"), "il 96 va calcolato, non scritto a mano");',
   ['Il punto unisce: `"Risultato: " . (12 * 8)`.', 'Le parentesi attorno al calcolo lo rendono più chiaro.']),
 L('03-variabili', 'Variabili',
   """Le variabili in PHP iniziano **sempre** con il dollaro `$`:

```php
$vite = 3;
$nome = "Pixel";
$vite = $vite - 1;   // ora 2
$vite += 5;          // ora 7
```""",
   '<?php\n$oro = 50;\n$oro += 10;\necho $oro . "\\n";',
   'Crea `$monete = 20`, poi **aggiungi 15** e infine **raddoppia**, aggiornando sempre la stessa variabile.',
   '<?php\n$monete = 20;\n$monete += 15;\n$monete *= 2;',
   'eq("monete finali", $monete, 70);',
   ['`$monete += 15;` e poi `$monete *= 2;`', 'Alla fine deve valere 70.']),
 L('04-operatori', 'Divisione intera e resto',
   """Oltre a `+ - * /`:

| | |
|---|---|
| `%` | resto: `17 % 5` → `2` |
| `intdiv(a, b)` | divisione intera: `intdiv(17, 5)` → `3` |
| `**` | potenza: `2 ** 3` → `8` |""",
   '<?php\necho intdiv(17, 5) . " " . 17 % 5 . "\\n";',
   '`$totale = 100` minuti: calcola le ore piene in `$ore` e i minuti avanzati in `$minuti`.',
   '<?php\n$totale = 100;\n$ore = intdiv($totale, 60);\n$minuti = $totale % 60;',
   'eq("ore", $ore, 1);\neq("minuti", $minuti, 40);',
   ['Un\'ora ha 60 minuti.', '`intdiv($totale, 60)` e `$totale % 60`.']),
 L('05-interpolazione', 'Variabili nel testo',
   """Dentro le virgolette **doppie** PHP sostituisce le variabili con il loro valore (*interpolazione*). Con le graffe è più sicuro:

```php
$nome = "Ada";
echo "Ciao $nome!\\n";
echo "Livello {$livello}\\n";
```

Con le virgolette **singole** invece non succede: `'Ciao $nome'` resta così com'è.""",
   '<?php\n$oro = 30;\necho "Hai {$oro} monete\\n";',
   'Con `$eroe = "Luna"` e `$livello = 4`, stampa `Luna è al livello 4` usando l\'interpolazione.',
   '<?php\n$eroe = "Luna";\n$livello = 4;\necho "{$eroe} è al livello {$livello}\\n";',
   'check("frase giusta", trim($OUTPUT) === "Luna è al livello 4", "atteso: Luna è al livello 4");',
   ['Usa le virgolette doppie.', '`echo "{$eroe} è al livello {$livello}\\n";`']),
 P('06-prevedi', 'Virgolette doppie e singole',
   'Ricorda: il punto unisce, le doppie virgolette interpolano, le singole no. E `"5" + 1` in PHP fa 6 (la stringa diventa numero), mentre `"5" . 1` fa `51`.',
   '<?php\n$x = 2;\necho "x vale $x\\n";',
   '<?php\n$a = 5;\n$b = "5";\necho $a + 1, "\\n";\necho $b . 1, "\\n";\necho "a = $a\\n";\necho \'a = $a\', "\\n";',
   ['`echo` accetta più valori separati da virgole.', 'Con le virgolette singole `$a` non viene sostituita.']),
], B('Boss: il negozio di pozioni', 'Il primo boss controlla i conti. Scrivi tutto nello stesso editor, una fase dopo l\'altra.', [
   ('Crea `$prezzo = 12` e `$quantita = 5`, poi `$totale` con il loro prodotto.', 'eq("totale", $totale, 60);', ['`$totale = $prezzo * $quantita;`', 'Le variabili hanno il `$`.']),
   ('Il cliente paga `$pagato = 100`. Calcola `$resto`, le monete da 20 (`$monete20`, divisione intera) e l\'`$avanzo`.', 'eq("resto", $resto, 40);\neq("monete da 20", $monete20, 2);\neq("avanzo", $avanzo, 0);', ['`intdiv($resto, 20)`', '`$resto % 20`']),
   ('Stampa `5 pozioni x 12 = 60, resto 40` usando l\'interpolazione.', 'check("scontrino", str_contains($OUTPUT, "5 pozioni x 12 = 60, resto 40"), "atteso: 5 pozioni x 12 = 60, resto 40");', ['Virgolette doppie con `{$quantita}` ecc.', 'Non dimenticare `\\n`.']),
 ], '<?php\n$prezzo = 12;\n$quantita = 5;\n$totale = $prezzo * $quantita;\n$pagato = 100;\n$resto = $pagato - $totale;\n$monete20 = intdiv($resto, 20);\n$avanzo = $resto % 20;\necho "{$quantita} pozioni x {$prezzo} = {$totale}, resto {$resto}\\n";'))

# ------------------------------------------------------------ 2
sec('Prendere decisioni', 'confronti, if, else, elseif, && || !, match, ternario e ??', [
 L('01-confronti', 'Vero o falso',
   """I confronti danno `true` o `false`:

| | |
|---|---|
| `===` uguale (anche nel tipo) | `!==` diverso |
| `<` `>` `<=` `>=` | minore, maggiore… |

Usa `===`: `5 == "5"` è vero, ma `5 === "5"` è falso, ed è quasi sempre quello che vuoi.""",
   '<?php\nvar_dump(5 > 3, 5 === "5");',
   'Con `$vite = 0`, crea `$sconfitto` che vale `true` se le vite sono uguali a 0 (usa un confronto).',
   '<?php\n$vite = 0;\n$sconfitto = $vite === 0;',
   'eq("sconfitto", $sconfitto, true);',
   ['`$sconfitto = $vite === 0;`', 'Tre uguali.']),
 L('02-if', 'Se... allora: if',
   """`if` esegue il blocco tra graffe solo se la condizione tra tonde è vera:

```php
if ($oro >= 100) {
    echo "Sei ricco!\\n";
}
```""",
   '<?php\n$vita = 5;\nif ($vita < 10) {\n    echo "Attento!\\n";\n}',
   'Con `$punti = 120`, stampa `Livello superato!` **solo se** i punti sono almeno 100.',
   '<?php\n$punti = 120;\nif ($punti >= 100) {\n    echo "Livello superato!\\n";\n}',
   'check("stampa il messaggio", str_contains($OUTPUT, "Livello superato!"));',
   ['La condizione è `$punti >= 100`.', 'Tonde per la condizione, graffe per il blocco.']),
 L('03-else', 'Altrimenti: else',
   """`else` dice cosa fare se la condizione è falsa:

```php
function parita($n) {
    if ($n % 2 === 0) {
        return "pari";
    } else {
        return "dispari";
    }
}
```

(Le funzioni le vedrai bene più avanti: per ora completa il corpo.)""",
   '<?php\n$eta = 15;\nif ($eta >= 18) {\n    echo "maggiorenne\\n";\n} else {\n    echo "minorenne\\n";\n}',
   'Completa `segno($n)`: `"positivo"` se `$n` è maggiore di 0, altrimenti `"non positivo"`.',
   '<?php\nfunction segno($n) {\n    if ($n > 0) {\n        return "positivo";\n    } else {\n        return "non positivo";\n    }\n}',
   'eq("5", segno(5), "positivo");\neq("-2", segno(-2), "non positivo");\neq("0", segno(0), "non positivo");',
   ['La condizione è `$n > 0`.', 'Nei blocchi `return "positivo";` e `return "non positivo";`.'],
   start=F('function segno($n) {\n    // scrivi qui\n}\n')),
 L('04-elseif', 'Più casi: elseif',
   """`elseif` aggiunge altri casi, controllati in ordine:

```php
if ($voto >= 9) {
    $g = "ottimo";
} elseif ($voto >= 6) {
    $g = "sufficiente";
} else {
    $g = "insufficiente";
}
```""",
   '<?php\n$t = 18;\nif ($t > 25) {\n    echo "caldo\\n";\n} elseif ($t > 15) {\n    echo "mite\\n";\n} else {\n    echo "freddo\\n";\n}',
   'Completa `rango($punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.',
   '<?php\nfunction rango($punti) {\n    if ($punti >= 90) {\n        return "oro";\n    } elseif ($punti >= 70) {\n        return "argento";\n    } elseif ($punti >= 50) {\n        return "bronzo";\n    } else {\n        return "nessuno";\n    }\n}',
   'eq("95", rango(95), "oro");\neq("70", rango(70), "argento");\neq("55", rango(55), "bronzo");\neq("10", rango(10), "nessuno");',
   ['Parti dalla soglia più alta.', '`elseif` è una parola sola.'], start=F('function rango($punti) {\n    // scrivi qui\n}\n')),
 L('05-logici', 'Combinare condizioni',
   """- `&&` (e): vere entrambe
- `||` (o): vera almeno una
- `!` (non): rovescia

```php
if ($oro >= 50 && $livello >= 3) { ... }
```""",
   '<?php\n$pioggia = false;\n$ombrello = true;\nvar_dump(!$pioggia || $ombrello);',
   'Completa `puoEntrare($eta, $biglietto)`: vero se l\'età è almeno 12 **e** c\'è il biglietto, oppure se l\'età è almeno 65.',
   '<?php\nfunction puoEntrare($eta, $biglietto) {\n    return ($eta >= 12 && $biglietto) || $eta >= 65;\n}',
   'eq("ragazzo con biglietto", puoEntrare(14, true), true);\neq("ragazzo senza", puoEntrare(14, false), false);\neq("bambino", puoEntrare(8, true), false);\neq("anziano", puoEntrare(70, false), true);',
   ['Due casi uniti da `||`.', '`return ($eta >= 12 && $biglietto) || $eta >= 65;`'], start=F('function puoEntrare($eta, $biglietto) {\n    // scrivi qui\n}\n')),
 L('06-match', 'Scegliere un valore: match',
   """`match` confronta un valore con vari casi (con `===`) e **restituisce** il risultato del caso giusto. `default` copre tutto il resto.

```php
$nome = match ($giorno) {
    1 => "lunedì",
    2 => "martedì",
    6, 7 => "weekend",
    default => "altro",
};
```""",
   '<?php\n$c = "r";\necho match ($c) {\n    "r" => "rosso",\n    "v" => "verde",\n    default => "?",\n} . "\\n";',
   'Completa `valore($rarita)` con `match`: `"comune"` → 1, `"raro"` → 5, `"epico"` e `"leggendario"` → 20, qualsiasi altra cosa → 0.',
   '<?php\nfunction valore($rarita) {\n    return match ($rarita) {\n        "comune" => 1,\n        "raro" => 5,\n        "epico", "leggendario" => 20,\n        default => 0,\n    };\n}',
   'eq("comune", valore("comune"), 1);\neq("raro", valore("raro"), 5);\neq("epico", valore("epico"), 20);\neq("leggendario", valore("leggendario"), 20);\neq("altro", valore("boh"), 0);',
   ['Due valori nello stesso caso si separano con la virgola.', 'Non dimenticare `default` e il `;` finale.'], start=F('function valore($rarita) {\n    // scrivi qui\n}\n')),
 L('07-ternario', 'Scorciatoie: ? : e ??',
   """- `cond ? a : b`: sceglie tra due valori
- `$x ?? "riserva"`: usa `$x` se esiste e non è `null`, altrimenti la riserva

```php
$stato = $vite > 0 ? "vivo" : "sconfitto";
$nome = $utente ?? "ospite";
```""",
   '<?php\n$n = 7;\necho ($n % 2 === 0 ? "pari" : "dispari") . "\\n";\n$titolo = null;\necho ($titolo ?? "senza titolo") . "\\n";',
   'Completa `saluto($nome)`: se `$nome` è `null` usa `"viaggiatore"` (con `??`) e restituisci `"Ciao, NOME!"`.',
   '<?php\nfunction saluto($nome) {\n    $n = $nome ?? "viaggiatore";\n    return "Ciao, {$n}!";\n}',
   'eq("con nome", saluto("Ada"), "Ciao, Ada!");\neq("senza", saluto(null), "Ciao, viaggiatore!");',
   ['`$n = $nome ?? "viaggiatore";`', 'Poi restituisci la frase con l\'interpolazione.'], start=F('function saluto($nome) {\n    // scrivi qui\n}\n')),
], B('Boss: il guardiano del ponte', 'Il guardiano fa passare solo chi rispetta le regole.', [
   ('Scrivi `pedaggio($eta)`: 0 sotto i 10 anni, 5 dai 10 ai 64, 2 dai 65 in su.', 'eq("bambino", pedaggio(6), 0);\neq("adulto", pedaggio(30), 5);\neq("10 anni", pedaggio(10), 5);\neq("anziano", pedaggio(70), 2);', ['`if ($eta < 10) return 0;`', 'Poi `elseif ($eta < 65)`.']),
   ('Scrivi `puoPassare($eta, $monete)`: vero se le monete bastano.', 'eq("bastano", puoPassare(30, 5), true);\neq("non bastano", puoPassare(30, 4), false);', ['Usa `pedaggio($eta)`.', '`return $monete >= pedaggio($eta);`']),
   ('Scrivi `messaggio($eta, $monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.', 'eq("passa", messaggio(30, 9), "Passa pure");\neq("mancano", messaggio(30, 2), "Ti mancano 3 monete");', ['Un ternario o un if.', 'Calcola prima `$manca = pedaggio($eta) - $monete;`.']),
 ], '<?php\nfunction pedaggio($eta) {\n    if ($eta < 10) {\n        return 0;\n    } elseif ($eta < 65) {\n        return 5;\n    }\n    return 2;\n}\n\nfunction puoPassare($eta, $monete) {\n    return $monete >= pedaggio($eta);\n}\n\nfunction messaggio($eta, $monete) {\n    $manca = pedaggio($eta) - $monete;\n    return puoPassare($eta, $monete) ? "Passa pure" : "Ti mancano {$manca} monete";\n}'))

# ------------------------------------------------------------ 3
sec('Array', 'liste, aggiungere, array associativi, count e in_array', [
 L('01-array', 'Creare un array',
   """Un **array** contiene più valori, tra parentesi quadre. Le posizioni partono da 0:

```php
$zaino = ["spada", "pozione", "mappa"];
echo $zaino[0];         // spada
echo count($zaino);     // 3
```""",
   '<?php\n$n = [4, 8, 15];\necho $n[1] . " " . count($n) . "\\n";',
   'Crea l\'array `$pianeti` con `"Mercurio"`, `"Venere"`, `"Terra"` e la variabile `$ultimo` con l\'ultimo elemento (usa `count`, non scrivere il nome).',
   '<?php\n$pianeti = ["Mercurio", "Venere", "Terra"];\n$ultimo = $pianeti[count($pianeti) - 1];',
   'eq("pianeti", $pianeti, ["Mercurio", "Venere", "Terra"]);\neq("ultimo", $ultimo, "Terra");\ncheck("con count", str_contains(file_get_contents(__DIR__ . "/main.php"), "count"), "usa count per trovare l\'ultimo");',
   ['L\'ultimo indice è `count($pianeti) - 1`.', '`$ultimo = $pianeti[count($pianeti) - 1];`']),
 L('02-aggiungere', 'Aggiungere e togliere',
   """- `$a[] = x;` aggiunge in fondo
- `array_pop($a)` toglie e restituisce l'ultimo
- `array_shift($a)` toglie e restituisce il primo
- `array_unshift($a, x)` aggiunge all'inizio""",
   '<?php\n$p = [1, 2];\n$p[] = 3;\necho array_pop($p) . " " . count($p) . "\\n";',
   'Completa `turno($coda, $nuovo)`: aggiunge `$nuovo` in fondo, toglie il **primo** elemento e restituisce un array `[uscito, codaAggiornata]`.',
   '<?php\nfunction turno($coda, $nuovo) {\n    $coda[] = $nuovo;\n    $uscito = array_shift($coda);\n    return [$uscito, $coda];\n}',
   'eq("turno", turno(["Ada", "Bob"], "Cid"), ["Ada", ["Bob", "Cid"]]);',
   ['`$coda[] = $nuovo;`', '`$uscito = array_shift($coda);`'], start=F('function turno($coda, $nuovo) {\n    // scrivi qui\n}\n')),
 L('03-associativi', 'Array associativi',
   """Un array può avere **chiavi** con un nome invece dei numeri (come un dizionario):

```php
$eroe = ["nome" => "Ada", "livello" => 7];
echo $eroe["nome"];
$eroe["oro"] = 50;      // aggiunge
$eroe["livello"]++;     // modifica
```""",
   '<?php\n$capitali = ["Italia" => "Roma", "Francia" => "Parigi"];\necho $capitali["Francia"] . "\\n";',
   'Crea `$drago` con `"nome" => "Fiamma"` e `"vita" => 100`; poi aggiungi `"elemento" => "fuoco"` e togli 30 alla vita.',
   '<?php\n$drago = ["nome" => "Fiamma", "vita" => 100];\n$drago["elemento"] = "fuoco";\n$drago["vita"] -= 30;',
   'eq("drago", $drago, ["nome" => "Fiamma", "vita" => 70, "elemento" => "fuoco"]);',
   ['La freccia `=>` collega chiave e valore.', '`$drago["vita"] -= 30;`']),
 L('04-cercare', 'Cercare negli array',
   """- `in_array($x, $a)`: `true` se il valore c'è
- `array_key_exists($k, $a)` o `isset($a[$k])`: la chiave c'è?
- `array_search($x, $a)`: la chiave del valore (o `false`)

```php
$prezzi = ["spada" => 50];
$p = $prezzi["arco"] ?? -1;    // -1 se manca
```""",
   '<?php\n$z = ["corda", "torcia"];\nvar_dump(in_array("torcia", $z));',
   'Completa `prezzo($listino, $oggetto)`: il prezzo, oppure `-1` se l\'oggetto non è nel listino.',
   '<?php\nfunction prezzo($listino, $oggetto) {\n    return $listino[$oggetto] ?? -1;\n}',
   'eq("presente", prezzo(["spada" => 50], "spada"), 50);\neq("assente", prezzo(["spada" => 50], "arco"), -1);',
   ['`??` evita l\'errore sulla chiave mancante.', '`return $listino[$oggetto] ?? -1;`'], start=F('function prezzo($listino, $oggetto) {\n    // scrivi qui\n}\n')),
 L('05-unset', 'Togliere per chiave: unset',
   """`unset($a[$chiave])` toglie un elemento da un array (associativo o no). Attenzione: negli array a indici numerici restano dei "buchi", e `array_values` rinumera da 0.

```php
$zaino = ["spada" => 1, "sasso" => 3];
unset($zaino["sasso"]);
```""",
   '<?php\n$v = ["a" => 1, "b" => 2];\nunset($v["a"]);\necho count($v) . "\\n";',
   'Completa `buttaVia($zaino, $oggetto)`: toglie la chiave `$oggetto` dall\'array associativo e lo restituisce (se la chiave non c\'è, lo restituisce invariato).',
   '<?php\nfunction buttaVia($zaino, $oggetto) {\n    unset($zaino[$oggetto]);\n    return $zaino;\n}',
   'eq("buttato", buttaVia(["spada" => 1, "sasso" => 3], "sasso"), ["spada" => 1]);\neq("assente", buttaVia(["spada" => 1], "arco"), ["spada" => 1]);',
   ['`unset($zaino[$oggetto]);`', 'Poi `return $zaino;` (unset su una chiave mancante non dà errore).'], start=F('function buttaVia($zaino, $oggetto) {\n    // scrivi qui\n}\n')),
], B('Boss: il magazzino', 'Il magazziniere vuole i conti in ordine.', [
   ('Crea l\'array associativo `$scorte` con `"mele" => 10`, `"pere" => 4`, `"kiwi" => 0`.', 'eq("scorte", $scorte, ["mele" => 10, "pere" => 4, "kiwi" => 0]);', ['Chiave `=>` valore.', 'Tre coppie separate da virgole.']),
   ('Scrivi `disponibile($scorte, $frutto)`: vero se il frutto esiste e la quantità è maggiore di 0.', 'eq("mele", disponibile($scorte, "mele"), true);\neq("kiwi", disponibile($scorte, "kiwi"), false);\neq("banane", disponibile($scorte, "banane"), false);', ['`($scorte[$frutto] ?? 0) > 0`', 'Restituisci il confronto.']),
   ('Scrivi `vendi($scorte, $frutto)`: se disponibile toglie 1 e restituisce le scorte aggiornate, altrimenti le restituisce invariate.', 'eq("venduta", vendi($scorte, "pere")["pere"], 3);\neq("esaurito", vendi($scorte, "kiwi")["kiwi"], 0);', ['Usa `disponibile`.', '`$scorte[$frutto]--;` e poi `return $scorte;`.']),
 ], '<?php\n$scorte = ["mele" => 10, "pere" => 4, "kiwi" => 0];\n\nfunction disponibile($scorte, $frutto) {\n    return ($scorte[$frutto] ?? 0) > 0;\n}\n\nfunction vendi($scorte, $frutto) {\n    if (disponibile($scorte, $frutto)) {\n        $scorte[$frutto]--;\n    }\n    return $scorte;\n}'))

# ------------------------------------------------------------ 4
sec('Ripetere con i cicli', 'for, while, foreach, foreach con chiavi, break e continue', [
 L('01-for', 'Ripetere N volte: for',
   """Il `for` ha tre parti: inizio, condizione, passo:

```php
for ($i = 0; $i < 3; $i++) {
    echo "giro $i\\n";
}
```""",
   '<?php\nfor ($i = 1; $i <= 3; $i++) {\n    echo str_repeat("*", $i) . "\\n";\n}',
   'Stampa i numeri da 0 a 4, uno per riga, con un `for`.',
   '<?php\nfor ($i = 0; $i < 5; $i++) {\n    echo $i . "\\n";\n}',
   'eq("da 0 a 4", explode("\\n", trim($OUTPUT)), ["0", "1", "2", "3", "4"]);',
   ['`for ($i = 0; $i < 5; $i++)`', 'Nel blocco `echo $i . "\\n";`.']),
 L('02-accumulatore', 'Sommare in un ciclo',
   """Un **accumulatore** parte da 0 e cresce a ogni giro:

```php
$totale = 0;
for ($n = 1; $n <= 3; $n++) {
    $totale += $n;
}
```""",
   '<?php\n$p = 1;\nfor ($n = 1; $n <= 4; $n++) {\n    $p *= $n;\n}\necho $p . "\\n";',
   'Completa `sommaFino($n)`: la somma dei numeri da 1 a `$n` con un ciclo.',
   '<?php\nfunction sommaFino($n) {\n    $totale = 0;\n    for ($i = 1; $i <= $n; $i++) {\n        $totale += $i;\n    }\n    return $totale;\n}',
   'eq("fino a 4", sommaFino(4), 10);\neq("fino a 100", sommaFino(100), 5050);\neq("fino a 0", sommaFino(0), 0);',
   ['Parti da `$totale = 0;`.', 'Il ciclo va da 1 a `$n` compreso.'], start=F('function sommaFino($n) {\n    // scrivi qui\n}\n')),
 L('03-while', 'Finché è vero: while',
   """`while` ripete finché la condizione è vera:

```php
$vite = 3;
while ($vite > 0) {
    $vite--;
}
```""",
   '<?php\n$n = 1;\nwhile ($n < 100) {\n    $n *= 2;\n}\necho $n . "\\n";',
   'Completa `anniPerRaddoppio($soldi)`: ogni anno i soldi crescono del 10% (`$soldi *= 1.1`); quanti anni servono per arrivare almeno al doppio?',
   '<?php\nfunction anniPerRaddoppio($soldi) {\n    $obiettivo = $soldi * 2;\n    $anni = 0;\n    while ($soldi < $obiettivo) {\n        $soldi *= 1.1;\n        $anni++;\n    }\n    return $anni;\n}',
   'eq("da 100", anniPerRaddoppio(100), 8);\neq("da 1", anniPerRaddoppio(1), 8);',
   ['Salva l\'obiettivo prima del ciclo.', 'Nel `while` aumenta i soldi e conta gli anni.'], start=F('function anniPerRaddoppio($soldi) {\n    // scrivi qui\n}\n')),
 L('04-foreach', 'Scorrere un array: foreach',
   """`foreach` passa per ogni elemento di un array:

```php
foreach ($zaino as $oggetto) {
    echo "$oggetto\\n";
}
```""",
   '<?php\n$voti = [7, 9, 6];\n$somma = 0;\nforeach ($voti as $v) {\n    $somma += $v;\n}\necho $somma . "\\n";',
   'Completa `contaSopra($numeri, $soglia)`: quanti numeri sono maggiori della soglia, con un `foreach`.',
   '<?php\nfunction contaSopra($numeri, $soglia) {\n    $c = 0;\n    foreach ($numeri as $n) {\n        if ($n > $soglia) {\n            $c++;\n        }\n    }\n    return $c;\n}',
   'eq("sopra 5", contaSopra([3, 7, 9, 5], 5), 2);\neq("vuoto", contaSopra([], 1), 0);',
   ['`foreach ($numeri as $n)`', 'Conta con `$c++` quando `$n > $soglia`.'], start=F('function contaSopra($numeri, $soglia) {\n    // scrivi qui\n}\n')),
 L('05-foreach-chiavi', 'foreach con chiave e valore',
   """Con `as $chiave => $valore` ottieni anche la chiave (utile con gli array associativi):

```php
$voti = ["Ada" => 9, "Bob" => 6];
foreach ($voti as $nome => $voto) {
    echo "$nome: $voto\\n";
}
```""",
   '<?php\n$p = ["mela" => 1, "pera" => 2];\nforeach ($p as $frutto => $prezzo) {\n    echo "$frutto costa $prezzo\\n";\n}',
   'Completa `promossi($voti)`: la lista dei nomi con voto **almeno 6**, nell\'ordine dell\'array.',
   '<?php\nfunction promossi($voti) {\n    $r = [];\n    foreach ($voti as $nome => $voto) {\n        if ($voto >= 6) {\n            $r[] = $nome;\n        }\n    }\n    return $r;\n}',
   'eq("promossi", promossi(["Zoe" => 7, "Bob" => 5, "Ada" => 6]), ["Zoe", "Ada"]);',
   ['`foreach ($voti as $nome => $voto)`', 'Aggiungi con `$r[] = $nome;`.'], start=F('function promossi($voti) {\n    // scrivi qui\n}\n')),
 L('06-break', 'Uscire o saltare: break e continue',
   """- `break` esce dal ciclo
- `continue` salta al giro successivo""",
   '<?php\nforeach ([1, 2, 3, 4, 5] as $n) {\n    if ($n === 4) break;\n    if ($n % 2 === 0) continue;\n    echo $n . "\\n";\n}',
   'Completa `primoMultiplo($numeri, $k)`: il primo numero multiplo di `$k`, oppure `null`. Fermati appena lo trovi.',
   '<?php\nfunction primoMultiplo($numeri, $k) {\n    $trovato = null;\n    foreach ($numeri as $n) {\n        if ($n % $k === 0) {\n            $trovato = $n;\n            break;\n        }\n    }\n    return $trovato;\n}',
   'eq("multiplo di 7", primoMultiplo([3, 14, 21], 7), 14);\neq("nessuno", primoMultiplo([1, 2, 4], 3), null);',
   ['`break` dopo aver salvato il numero.', 'Oppure `return $n;` direttamente nel ciclo.'], start=F('function primoMultiplo($numeri, $k) {\n    // scrivi qui\n}\n')),
], B('Boss: la torre dei cento piani', 'Ogni fase richiede un ciclo diverso.', [
   ('Scrivi `pariFino($n)`: l\'array dei pari da 2 a `$n` compreso.', 'eq("fino a 10", pariFino(10), [2, 4, 6, 8, 10]);\neq("fino a 1", pariFino(1), []);', ['Un `for` che parte da 2 e sale di 2.', '`$r[] = $i;`']),
   ('Scrivi `scale($piani)`: quante scale servono se ognuna sale 3 piani. Usa un `while`.', 'eq("10 piani", scale(10), 4);\neq("9 piani", scale(9), 3);\neq("0", scale(0), 0);', ['`$saliti = 0; $n = 0;`', '`while ($saliti < $piani)`']),
   ('Scrivi `riepilogo($piani)`: riceve `["nome piano" => abitanti]` e restituisce la stringa `"A:3, B:0"` (coppie separate da virgola e spazio).', 'eq("riepilogo", riepilogo(["A" => 3, "B" => 0]), "A:3, B:0");\neq("vuoto", riepilogo([]), "");', ['Raccogli le parti in un array con `foreach ($piani as $nome => $n)`.', 'Poi `implode(", ", $parti)`.']),
 ], '<?php\nfunction pariFino($n) {\n    $r = [];\n    for ($i = 2; $i <= $n; $i += 2) {\n        $r[] = $i;\n    }\n    return $r;\n}\n\nfunction scale($piani) {\n    $saliti = 0;\n    $n = 0;\n    while ($saliti < $piani) {\n        $saliti += 3;\n        $n++;\n    }\n    return $n;\n}\n\nfunction riepilogo($piani) {\n    $parti = [];\n    foreach ($piani as $nome => $n) {\n        $parti[] = "{$nome}:{$n}";\n    }\n    return implode(", ", $parti);\n}'))

# ------------------------------------------------------------ 5
sec('Funzioni', 'function e return, tipi, valori predefiniti, null, arrow function', [
 L('01-function', 'Definire una funzione',
   """Una funzione si definisce con `function` e **restituisce** un valore con `return`:

```php
function doppio($n) {
    return $n * 2;
}
echo doppio(5);   // 10
```""",
   '<?php\nfunction area($b, $h) {\n    return $b * $h;\n}\necho area(3, 4) . "\\n";',
   'Definisci `media($a, $b)` che restituisce la media dei due numeri.',
   '<?php\nfunction media($a, $b) {\n    return ($a + $b) / 2;\n}',
   'eq("4 e 6", media(4, 6), 5);\neq("1 e 2", media(1, 2), 1.5);',
   ['Somma e dividi per 2, con le parentesi.', '`return ($a + $b) / 2;`']),
 L('02-tipi', 'Tipi dei parametri e del ritorno',
   """In PHP moderno si scrivono i **tipi**: davanti ai parametri e dopo i due punti per il ritorno. Se arriva un tipo sbagliato, PHP dà errore.

```php
function saluta(string $nome, int $volte): string {
    return str_repeat("Ciao $nome! ", $volte);
}
```

Tipi comuni: `int`, `float`, `string`, `bool`, `array`.""",
   '<?php\nfunction quadrato(int $x): int {\n    return $x * $x;\n}\necho quadrato(7) . "\\n";',
   'Definisci `etichetta(string $nome, int $quantita): string` che restituisce ad esempio `"3 x mela"`.',
   '<?php\nfunction etichetta(string $nome, int $quantita): string {\n    return "{$quantita} x {$nome}";\n}',
   'eq("etichetta", etichetta("mela", 3), "3 x mela");\n$f = new ReflectionFunction("etichetta");\ncheck("tipi dei parametri", (string) $f->getParameters()[0]->getType() === "string" && (string) $f->getParameters()[1]->getType() === "int", "parametri tipizzati: string e int");\ncheck("tipo di ritorno", (string) $f->getReturnType() === "string", "ritorno di tipo string");',
   ['`function etichetta(string $nome, int $quantita): string`', 'Interpolazione: `"{$quantita} x {$nome}"`.']),
 L('03-default', 'Valori predefiniti',
   """Un parametro può avere un valore predefinito, usato se non viene passato:

```php
function saluta(string $nome, string $saluto = "Ciao"): string {
    return "$saluto $nome";
}
saluta("Ada");          // Ciao Ada
saluta("Ada", "Ehi");   // Ehi Ada
```""",
   '<?php\nfunction potenza(int $b, int $e = 2): int {\n    return $b ** $e;\n}\necho potenza(3) . " " . potenza(2, 5) . "\\n";',
   'Definisci `prezzoFinale(float $prezzo, int $sconto = 0): float` (lo sconto è una percentuale).',
   '<?php\nfunction prezzoFinale(float $prezzo, int $sconto = 0): float {\n    return $prezzo * (100 - $sconto) / 100;\n}',
   'eq("senza sconto", prezzoFinale(50), 50);\neq("20%", prezzoFinale(50, 20), 40);',
   ['`int $sconto = 0`', '`return $prezzo * (100 - $sconto) / 100;`']),
 L('04-nullable', 'Valori che possono mancare: ?tipo',
   """Un `?` davanti al tipo vuol dire "questo tipo **oppure null**":

```php
function trova(array $lista, string $nome): ?int {
    $i = array_search($nome, $lista);
    return $i === false ? null : $i;
}
```""",
   '<?php\nfunction iniziale(?string $nome): string {\n    return $nome === null ? "?" : $nome[0];\n}\necho iniziale("Ada") . iniziale(null) . "\\n";',
   'Definisci `primoPari(array $numeri): ?int`: il primo numero pari, oppure `null`.',
   '<?php\nfunction primoPari(array $numeri): ?int {\n    foreach ($numeri as $n) {\n        if ($n % 2 === 0) {\n            return $n;\n        }\n    }\n    return null;\n}',
   'eq("trovato", primoPari([3, 8, 10]), 8);\neq("nessuno", primoPari([1, 3]), null);\ncheck("tipo ?int", (string) (new ReflectionFunction("primoPari"))->getReturnType() === "?int", "il tipo di ritorno deve essere ?int");',
   ['Il tipo di ritorno è `?int`.', 'Dopo il ciclo `return null;`.']),
 L('05-arrow', 'Funzioni freccia: fn',
   """Le **arrow function** `fn` sono funzioni brevi di una sola espressione, che vedono le variabili intorno:

```php
$doppio = fn($n) => $n * 2;
echo $doppio(4);   // 8

$k = 3;
$perK = fn($n) => $n * $k;   // usa $k da fuori
```""",
   '<?php\n$quadrato = fn($x) => $x * $x;\necho $quadrato(9) . "\\n";',
   'Crea la funzione `moltiplicatore(int $k)` che **restituisce** una funzione freccia che moltiplica per `$k`.',
   '<?php\nfunction moltiplicatore(int $k) {\n    return fn($x) => $x * $k;\n}',
   '$triplo = moltiplicatore(3);\neq("triplo", $triplo(5), 15);\neq("doppio", moltiplicatore(2)(7), 14);',
   ['`return fn($x) => $x * $k;`', 'La freccia "ricorda" `$k`.']),
], B('Boss: l\'alchimista delle formule', 'L\'alchimista parla solo per funzioni tipizzate.', [
   ('Scrivi `celsiusAFahrenheit(float $c): float` (F = C × 9 / 5 + 32).', 'eq("0", celsiusAFahrenheit(0), 32);\neq("100", celsiusAFahrenheit(100), 212);', ['`return $c * 9 / 5 + 32;`', 'Tipi `float`.']),
   ('Scrivi `descrivi(float $c, string $unita = "C"): string` → `"20 C"` o, con `"F"`, `"68 F"`.', 'eq("celsius", descrivi(20), "20 C");\neq("fahrenheit", descrivi(20, "F"), "68 F");', ['Se `$unita === "F"` converti.', 'Interpolazione con il valore.']),
   ('Scrivi `converti(array $lista, callable $f): array` che applica `$f` a ogni elemento (con un ciclo).', 'eq("converte", converti([0, 100], fn($c) => celsiusAFahrenheit($c)), [32, 212]);', ['`foreach ($lista as $x) { $r[] = $f($x); }`', 'Il tipo per una funzione è `callable`.']),
 ], '<?php\nfunction celsiusAFahrenheit(float $c): float {\n    return $c * 9 / 5 + 32;\n}\n\nfunction descrivi(float $c, string $unita = "C"): string {\n    if ($unita === "F") {\n        return celsiusAFahrenheit($c) . " F";\n    }\n    return "{$c} C";\n}\n\nfunction converti(array $lista, callable $f): array {\n    $r = [];\n    foreach ($lista as $x) {\n        $r[] = $f($x);\n    }\n    return $r;\n}'))

# ------------------------------------------------------------ 6
sec('Stringhe', 'lunghezza e maiuscole, substr, cercare e sostituire, explode e implode, sprintf', [
 L('01-strlen', 'Lunghezza e maiuscole',
   """Funzioni base sulle stringhe:

```php
strlen("pixel");        // 5
strtoupper("ciao");     // CIAO
strtolower("CIAO");     // ciao
ucfirst("ada");         // Ada
trim("  ciao  ");       // "ciao"
```

Per testi con lettere accentate esistono le versioni `mb_` (`mb_strlen`, `mb_strtoupper`).""",
   '<?php\necho strtoupper(trim("  drago ")) . " " . strlen("drago") . "\\n";',
   'Definisci `pulisci(string $nome): string`: toglie gli spazi ai lati, mette tutto in minuscolo e poi la prima lettera maiuscola (`"  aDA "` → `"Ada"`).',
   '<?php\nfunction pulisci(string $nome): string {\n    return ucfirst(strtolower(trim($nome)));\n}',
   'eq("aDA", pulisci("  aDA "), "Ada");\neq("bob", pulisci("bob"), "Bob");',
   ['Applica le funzioni una dentro l\'altra.', '`ucfirst(strtolower(trim($nome)))`']),
 L('02-substr', 'Pezzi di stringa: substr',
   """`substr($s, inizio, lunghezza)` prende un pezzo; con un inizio negativo conta dalla fine:

```php
substr("programmare", 0, 3);   // "pro"
substr("programmare", 3);      // "grammare"
substr("programmare", -2);     // "re"
```""",
   '<?php\necho substr("dragone", 0, 5) . "\\n";',
   'Definisci `codice(string $nome): string`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).',
   '<?php\nfunction codice(string $nome): string {\n    return substr($nome, 0, 3) . substr($nome, -2);\n}',
   'eq("Leonardo", codice("Leonardo"), "Leodo");\neq("Pixel", codice("Pixel"), "Pixel");',
   ['Le prime 3: `substr($nome, 0, 3)`.', 'Le ultime 2: `substr($nome, -2)`.']),
 L('03-cercare', 'Cercare e sostituire',
   """- `str_contains($s, "ago")`, `str_starts_with`, `str_ends_with` → `true`/`false`
- `strpos($s, "ago")` → la posizione, o `false`
- `str_replace("a", "b", $s)` → sostituisce tutte le occorrenze
- `substr_count($s, "a")` → quante volte compare""",
   '<?php\n$f = "banana";\nvar_dump(str_contains($f, "nan"));\necho substr_count($f, "a") . " " . str_replace("a", "o", $f) . "\\n";',
   'Definisci `censura(string $frase, string $parola): string`: sostituisce ogni occorrenza della parola con tanti `*` quante sono le sue lettere.',
   '<?php\nfunction censura(string $frase, string $parola): string {\n    return str_replace($parola, str_repeat("*", strlen($parola)), $frase);\n}',
   'eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***");\neq("niente", censura("tutto ok", "bug"), "tutto ok");',
   ['`str_repeat("*", strlen($parola))` crea gli asterischi.', '`str_replace($parola, ..., $frase)`']),
 L('04-explode', 'Spezzare e unire: explode e implode',
   """- `explode(" ", $testo)` spezza la stringa in un **array**
- `implode("-", $array)` fa il contrario

```php
explode(",", "a,b,c");       // ["a", "b", "c"]
implode(" | ", ["x", "y"]);  // "x | y"
```""",
   '<?php\n$p = explode(" ", "il gatto nero");\necho count($p) . " " . implode("_", $p) . "\\n";',
   'Definisci `slug(string $titolo): string`: tutto minuscolo e le parole unite da trattini (`"Il Drago Rosso"` → `"il-drago-rosso"`).',
   '<?php\nfunction slug(string $titolo): string {\n    return implode("-", explode(" ", strtolower($titolo)));\n}',
   'eq("titolo", slug("Il Drago Rosso"), "il-drago-rosso");\neq("una parola", slug("Bit"), "bit");',
   ['Prima `strtolower`, poi `explode(" ", ...)`.', 'Infine `implode("-", ...)`.']),
 L('05-sprintf', 'Formattare: sprintf e number_format',
   """`sprintf` costruisce una stringa con dei **segnaposto**:

| | |
|---|---|
| `%s` | testo |
| `%d` | intero |
| `%.2f` | decimale con 2 cifre |
| `%05d` | intero con zeri davanti (5 cifre) |

`number_format(1234.5, 2, ",", ".")` → `"1.234,50"` (formato italiano).""",
   '<?php\necho sprintf("%s ha %d anni e %.2f euro", "Ada", 36, 9.5) . "\\n";',
   'Definisci `scontrino(string $cosa, float $prezzo): string` che restituisce ad esempio `"mela.......3,50 €"`: il nome, puntini fino a 11 caratteri in totale, poi il prezzo con la virgola e 2 decimali, uno spazio e `€`. (Usa `str_pad($cosa, 11, ".")` e `number_format`.)',
   '<?php\nfunction scontrino(string $cosa, float $prezzo): string {\n    return str_pad($cosa, 11, ".") . number_format($prezzo, 2, ",", ".") . " €";\n}',
   'eq("mela", scontrino("mela", 3.5), "mela.......3,50 €");\neq("spada", scontrino("spada", 1250), "spada......1.250,00 €");',
   ['`str_pad($cosa, 11, ".")` aggiunge i puntini.', '`number_format($prezzo, 2, ",", ".")`']),
], B('Boss: lo scriba delle pergamene', 'Lo scriba corregge pergamene.', [
   ('Scrivi `acronimo(string $frase): string`: le iniziali maiuscole delle parole.', 'eq("PNG", acronimo("portable network graphics"), "PNG");', ['`explode(" ", $frase)` e prendi `$p[0]`.', 'Alla fine `strtoupper`.']),
   ('Scrivi `palindroma(string $s): bool`: vera se, senza spazi e in minuscolo, si legge uguale al contrario (`strrev` rovescia una stringa).', 'eq("anna", palindroma("Anna"), true);\neq("frase", palindroma("I topi non avevano nipoti"), true);\neq("no", palindroma("pixel"), false);', ['`$p = strtolower(str_replace(" ", "", $s));`', '`return $p === strrev($p);`']),
   ('Scrivi `parolaPiuLunga(string $frase): string` (a parità, la prima).', 'eq("lunga", parolaPiuLunga("il drago dormiva sereno"), "dormiva");\neq("parità", parolaPiuLunga("re su"), "re");', ['Scorri le parole tenendo la migliore.', 'Aggiorna solo se `strlen($p) > strlen($migliore)`.']),
 ], '<?php\nfunction acronimo(string $frase): string {\n    $r = "";\n    foreach (explode(" ", $frase) as $p) {\n        $r .= $p[0];\n    }\n    return strtoupper($r);\n}\n\nfunction palindroma(string $s): bool {\n    $p = strtolower(str_replace(" ", "", $s));\n    return $p === strrev($p);\n}\n\nfunction parolaPiuLunga(string $frase): string {\n    $migliore = "";\n    foreach (explode(" ", $frase) as $p) {\n        if (strlen($p) > strlen($migliore)) {\n            $migliore = $p;\n        }\n    }\n    return $migliore;\n}'))

# ------------------------------------------------------------ 7
sec('Funzioni sugli array', 'array_map, array_filter, sort, usort, array_sum e array_keys', [
 L('01-map', 'Trasformare: array_map',
   """`array_map(funzione, array)` crea un nuovo array applicando la funzione a ogni elemento:

```php
array_map(fn($n) => $n * 10, [1, 2, 3]);   // [10, 20, 30]
```""",
   '<?php\necho implode(" ", array_map(fn($p) => $p * 2, [10, 20])) . "\\n";',
   'Definisci `lunghezze(array $parole): array` con `array_map`: le lunghezze delle parole.',
   '<?php\nfunction lunghezze(array $parole): array {\n    return array_map(fn($p) => strlen($p), $parole);\n}',
   'eq("lunghezze", lunghezze(["re", "drago", "elfo"]), [2, 5, 4]);',
   ['`array_map(fn($p) => strlen($p), $parole)`', 'Attenzione: in `array_map` la funzione viene **prima** dell\'array.']),
 L('02-filter', 'Selezionare: array_filter',
   """`array_filter(array, funzione)` tiene gli elementi per cui la funzione dà `true`. Attenzione: **mantiene le chiavi originali**; per ricominciare da 0 si usa `array_values`.

```php
$pari = array_values(array_filter([1, 2, 3, 4], fn($n) => $n % 2 === 0));   // [2, 4]
```""",
   '<?php\n$v = [4, 7, 9];\necho count(array_filter($v, fn($x) => $x >= 6)) . "\\n";',
   'Definisci `sopraMedia(array $numeri): array`: i numeri maggiori della media (con indici da 0).',
   '<?php\nfunction sopraMedia(array $numeri): array {\n    $media = array_sum($numeri) / count($numeri);\n    return array_values(array_filter($numeri, fn($n) => $n > $media));\n}',
   'eq("sopra", sopraMedia([1, 5, 9, 3]), [5, 9]);',
   ['`array_sum($numeri) / count($numeri)` è la media.', 'Avvolgi con `array_values` per riavere gli indici 0, 1, …']),
 L('03-sort', 'Ordinare: sort e rsort',
   """- `sort($a)`: ordina crescente, **modificando** l'array
- `rsort($a)`: decrescente
- `asort` / `arsort`: per valore, mantenendo le chiavi
- `ksort`: per chiave

Le funzioni di ordinamento restituiscono `true`, non l'array!""",
   '<?php\n$n = [5, 20, 3];\nsort($n);\necho implode(" ", $n) . "\\n";',
   'Definisci `podio(array $punteggi): array`: i 3 punteggi più alti, dal più alto (`array_slice($a, 0, 3)` prende i primi 3).',
   '<?php\nfunction podio(array $punteggi): array {\n    rsort($punteggi);\n    return array_slice($punteggi, 0, 3);\n}',
   'eq("podio", podio([40, 90, 10, 70, 85]), [90, 85, 70]);',
   ['`rsort($punteggi);` (l\'array passato è una copia: l\'originale non cambia).', 'Poi `array_slice($punteggi, 0, 3)`.']),
 L('04-usort', 'Ordinare a modo tuo: usort',
   """`usort($a, funzione)` ordina con una funzione di **confronto** che restituisce un numero negativo, zero o positivo. L'operatore **astronave** `<=>` fa proprio questo:

```php
usort($eroi, fn($a, $b) => $b["punti"] <=> $a["punti"]);   // per punti, decrescente
```""",
   '<?php\n$p = ["kiwi", "banana", "fico"];\nusort($p, fn($a, $b) => strlen($a) <=> strlen($b));\necho implode(" ", $p) . "\\n";',
   'Definisci `classifica(array $giocatori): array`: riceve array `["nome" => ..., "punti" => ...]` e li ordina per punti **decrescenti** e, a parità, per nome.',
   '<?php\nfunction classifica(array $giocatori): array {\n    usort($giocatori, fn($a, $b) => [$b["punti"], $a["nome"]] <=> [$a["punti"], $b["nome"]]);\n    return $giocatori;\n}',
   '$c = classifica([["nome" => "Bob", "punti" => 5], ["nome" => "Cid", "punti" => 9], ["nome" => "Ada", "punti" => 9]]);\neq("ordine", array_column($c, "nome"), ["Ada", "Cid", "Bob"]);',
   ['L\'astronave confronta anche array, elemento per elemento.', '`[$b["punti"], $a["nome"]] <=> [$a["punti"], $b["nome"]]`']),
 L('05-utili', 'Funzioni utili: sum, keys, column, unique',
   """```php
array_sum([1, 2, 3]);                  // 6
array_keys(["a" => 1, "b" => 2]);      // ["a", "b"]
array_column($righe, "nome");          // la colonna "nome" di un array di array
array_unique([1, 1, 2]);               // [1, 2] (chiavi originali!)
max([3, 9, 1]);                        // 9
```""",
   '<?php\n$r = [["n" => "a", "v" => 1], ["n" => "b", "v" => 5]];\necho array_sum(array_column($r, "v")) . "\\n";',
   'Definisci `totaleCarrello(array $carrello): float`: riceve righe `["prezzo" => ..., "quantita" => ...]` e restituisce la somma di prezzo × quantità.',
   '<?php\nfunction totaleCarrello(array $carrello): float {\n    return array_sum(array_map(fn($r) => $r["prezzo"] * $r["quantita"], $carrello));\n}',
   'eq("totale", totaleCarrello([["prezzo" => 2.5, "quantita" => 2], ["prezzo" => 10, "quantita" => 1]]), 15);\neq("vuoto", totaleCarrello([]), 0);',
   ['Prima `array_map` per i subtotali.', 'Poi `array_sum`.']),
], B('Boss: il quartiermastro', 'Il quartiermastro gestisce l\'inventario della nave.', [
   ('Scrivi `nomiCostosi(array $oggetti, int $soglia): array`: i nomi degli oggetti (`["nome", "prezzo"]`) con prezzo almeno uguale alla soglia, in ordine alfabetico.', 'eq("costosi", nomiCostosi([["nome" => "spada", "prezzo" => 50], ["nome" => "arco", "prezzo" => 70], ["nome" => "mela", "prezzo" => 1]], 50), ["arco", "spada"]);', ['`array_filter` poi `array_column(..., "nome")`.', 'Infine `sort`.']),
   ('Scrivi `perPrezzo(array $oggetti): array`: gli oggetti ordinati per prezzo crescente.', 'eq("ordine", array_column(perPrezzo([["nome" => "b", "prezzo" => 9], ["nome" => "a", "prezzo" => 2]]), "nome"), ["a", "b"]);', ['`usort` con `<=>`.', 'Restituisci l\'array ordinato.']),
   ('Scrivi `valoreTotale(array $oggetti): int` con `array_sum` e `array_column`.', 'eq("totale", valoreTotale([["nome" => "a", "prezzo" => 5], ["nome" => "b", "prezzo" => 7]]), 12);\neq("vuoto", valoreTotale([]), 0);', ['`array_column($oggetti, "prezzo")`', 'Poi `array_sum`.']),
 ], '<?php\nfunction nomiCostosi(array $oggetti, int $soglia): array {\n    $nomi = array_column(array_filter($oggetti, fn($o) => $o["prezzo"] >= $soglia), "nome");\n    sort($nomi);\n    return $nomi;\n}\n\nfunction perPrezzo(array $oggetti): array {\n    usort($oggetti, fn($a, $b) => $a["prezzo"] <=> $b["prezzo"]);\n    return $oggetti;\n}\n\nfunction valoreTotale(array $oggetti): int {\n    return array_sum(array_column($oggetti, "prezzo"));\n}'))

# ------------------------------------------------------------ 8
sec('Classi e oggetti', 'class e new, costruttore, metodi, private, promozione nel costruttore, static', [
 L('01-classe', 'Una classe e i suoi oggetti',
   """Una **classe** è uno stampo per creare oggetti con `new`. Le proprietà si dichiarano con il tipo; `$this` è l'oggetto stesso e `->` accede a proprietà e metodi.

```php
class Eroe {
    public string $nome;
    public int $vita = 100;

    public function __construct(string $nome) {
        $this->nome = $nome;
    }
}
$ada = new Eroe("Ada");
echo $ada->nome;
```""",
   '<?php\nclass Punto {\n    public int $x = 0;\n    public int $y = 0;\n}\n$p = new Punto();\n$p->x = 3;\necho $p->x . "\\n";',
   'Crea la classe `Pozione` con le proprietà `nome` (string), `potenza` (int) e `usata` (bool, parte da `false`), e un costruttore che riceve nome e potenza.',
   '<?php\nclass Pozione {\n    public string $nome;\n    public int $potenza;\n    public bool $usata = false;\n\n    public function __construct(string $nome, int $potenza) {\n        $this->nome = $nome;\n        $this->potenza = $potenza;\n    }\n}',
   '$p = new Pozione("cura", 20);\neq("nome", $p->nome, "cura");\neq("potenza", $p->potenza, 20);\neq("non usata", $p->usata, false);',
   ['`public function __construct(string $nome, int $potenza)`', 'Dentro: `$this->nome = $nome;` ecc.']),
 L('02-metodi', 'Metodi',
   """I **metodi** sono funzioni della classe che lavorano sui dati con `$this`:

```php
class Conto {
    public int $saldo = 0;
    public function deposita(int $x): void {
        $this->saldo += $x;
    }
}
```""",
   '<?php\nclass Contatore {\n    public int $n = 0;\n    public function clic(): void {\n        $this->n++;\n    }\n}\n$c = new Contatore();\n$c->clic();\necho $c->n . "\\n";',
   'Crea la classe `Eroe` (costruttore con il nome, `vita` 100) e il metodo `colpito(int $danno): int` che toglie vita (minimo 0) e restituisce la vita rimasta.',
   '<?php\nclass Eroe {\n    public string $nome;\n    public int $vita = 100;\n\n    public function __construct(string $nome) {\n        $this->nome = $nome;\n    }\n\n    public function colpito(int $danno): int {\n        $this->vita = max(0, $this->vita - $danno);\n        return $this->vita;\n    }\n}',
   '$e = new Eroe("Ada");\neq("colpo", $e->colpito(30), 70);\neq("minimo 0", $e->colpito(500), 0);',
   ['Nel metodo usa `$this->vita`.', '`max(0, $this->vita - $danno)`']),
 L('03-private', 'Proteggere i dati: private',
   """- `public`: accessibile da fuori
- `private`: solo **dentro** la classe

Così i dati si cambiano solo tramite metodi che controllano che tutto sia valido.

```php
class Conto {
    private int $saldo = 0;
    public function saldo(): int { return $this->saldo; }
}
```""",
   '<?php\nclass Segreto {\n    private int $codice = 42;\n    public function rivela(): int {\n        return $this->codice;\n    }\n}\necho (new Segreto())->rivela() . "\\n";',
   'Crea la classe `Salvadanaio` con `private int $monete = 0`, il metodo `inserisci(int $n): void` (ignora i numeri non positivi) e `totale(): int`.',
   '<?php\nclass Salvadanaio {\n    private int $monete = 0;\n\n    public function inserisci(int $n): void {\n        if ($n > 0) {\n            $this->monete += $n;\n        }\n    }\n\n    public function totale(): int {\n        return $this->monete;\n    }\n}',
   '$s = new Salvadanaio();\n$s->inserisci(5);\n$s->inserisci(-3);\neq("totale", $s->totale(), 5);\ncheck("monete private", (new ReflectionProperty("Salvadanaio", "monete"))->isPrivate(), "la proprietà monete deve essere private");',
   ['`private int $monete = 0;`', 'Controlla `$n > 0` prima di aggiungere.']),
 L('04-promozione', 'Proprietà nel costruttore',
   """Scorciatoia di PHP 8: scrivendo la visibilità davanti ai parametri del costruttore, le proprietà vengono **create e assegnate da sole** (*constructor promotion*):

```php
class Punto {
    public function __construct(
        public int $x,
        public int $y,
    ) {}
}
$p = new Punto(3, 4);
```""",
   '<?php\nclass Carta {\n    public function __construct(public string $seme, public int $valore) {}\n}\n$c = new Carta("cuori", 7);\necho "{$c->valore} di {$c->seme}\\n";',
   'Crea la classe `Mostro` con il costruttore promosso `(public string $nome, public int $livello = 1)` e il metodo `descrivi(): string` che restituisce ad esempio `"Slime (lv 3)"`.',
   '<?php\nclass Mostro {\n    public function __construct(public string $nome, public int $livello = 1) {}\n\n    public function descrivi(): string {\n        return "{$this->nome} (lv {$this->livello})";\n    }\n}',
   'eq("descrizione", (new Mostro("Slime", 3))->descrivi(), "Slime (lv 3)");\neq("livello predefinito", (new Mostro("Topo"))->livello, 1);',
   ['`public function __construct(public string $nome, public int $livello = 1) {}`', 'Interpolazione con `{$this->nome}`.']),
 L('05-static', 'Proprietà e metodi statici',
   """`static` appartiene alla **classe**, non ai singoli oggetti. Si usa con `NomeClasse::` (o `self::` dentro la classe).

```php
class Dado {
    public static int $lanci = 0;
    public static function facce(): int { return 6; }
}
echo Dado::facce();
```""",
   '<?php\nclass Contatore {\n    public static int $totale = 0;\n    public function __construct() {\n        self::$totale++;\n    }\n}\nnew Contatore();\nnew Contatore();\necho Contatore::$totale . "\\n";',
   'Crea la classe `Moneta` con costruttore promosso `(public float $valore)` e il metodo statico `daCentesimi(int $c): Moneta` che crea una moneta con valore `$c / 100`.',
   '<?php\nclass Moneta {\n    public function __construct(public float $valore) {}\n\n    public static function daCentesimi(int $c): Moneta {\n        return new Moneta($c / 100);\n    }\n}',
   '$m = Moneta::daCentesimi(250);\ncheck("è una Moneta", $m instanceof Moneta);\neq("valore", $m->valore, 2.5);',
   ['`public static function daCentesimi(int $c): Moneta`', '`return new Moneta($c / 100);`']),
], B('Boss: l\'arena degli oggetti', 'Nell\'arena combattono oggetti.', [
   ('Crea `Combattente` con costruttore promosso `(public string $nome, public int $vita, public int $forza)`, i metodi `vivo(): bool`, `subisci(int $d): void` (vita minima 0) e `colpisci(Combattente $altro): void`.', '$a = new Combattente("A", 30, 10);\n$b = new Combattente("B", 15, 4);\n$a->colpisci($b);\neq("colpo", $b->vita, 5);\n$a->colpisci($b);\neq("minimo 0", $b->vita, 0);\neq("sconfitto", $b->vivo(), false);', ['`$altro->subisci($this->forza);`', '`$this->vita = max(0, $this->vita - $d);`']),
   ('Aggiungi una proprietà **statica** `$colpiTotali` che conta tutti i colpi dati da qualsiasi combattente.', 'Combattente::$colpiTotali = 0;\n$x = new Combattente("X", 10, 1);\n$y = new Combattente("Y", 10, 1);\n$x->colpisci($y);\n$y->colpisci($x);\neq("colpi", Combattente::$colpiTotali, 2);', ['`public static int $colpiTotali = 0;`', 'In `colpisci`: `self::$colpiTotali++;`']),
   ('Scrivi la funzione `duello(Combattente $a, Combattente $b): string`: colpiscono a turno (prima `$a`) finché uno cade; restituisce il nome del vincitore.', 'eq("duello", duello(new Combattente("Ada", 20, 8), new Combattente("Bob", 30, 5)), "Ada");', ['`while ($a->vivo() && $b->vivo())`', 'Controlla `$b->vivo()` prima che risponda.']),
 ], '<?php\nclass Combattente {\n    public static int $colpiTotali = 0;\n\n    public function __construct(public string $nome, public int $vita, public int $forza) {}\n\n    public function vivo(): bool {\n        return $this->vita > 0;\n    }\n\n    public function subisci(int $d): void {\n        $this->vita = max(0, $this->vita - $d);\n    }\n\n    public function colpisci(Combattente $altro): void {\n        self::$colpiTotali++;\n        $altro->subisci($this->forza);\n    }\n}\n\nfunction duello(Combattente $a, Combattente $b): string {\n    while ($a->vivo() && $b->vivo()) {\n        $a->colpisci($b);\n        if ($b->vivo()) {\n            $b->colpisci($a);\n        }\n    }\n    return $a->vivo() ? $a->nome : $b->nome;\n}'))

# ------------------------------------------------------------ 9
sec('Oggetti avanzati', 'ereditarietà, interfacce, classi astratte, readonly, enum', [
 L('01-extends', 'Ereditarietà: extends',
   """Con `extends` una classe eredita proprietà e metodi di un'altra e può ridefinirne alcuni. `parent::` chiama la versione della classe madre.

```php
class Animale {
    public function verso(): string { return "..."; }
}
class Gatto extends Animale {
    public function verso(): string { return "miao"; }
}
```""",
   '<?php\nclass A {\n    public function saluta(): string { return "ciao"; }\n}\nclass B extends A {\n    public function saluta(): string { return parent::saluta() . "!"; }\n}\necho (new B())->saluta() . "\\n";',
   'Data la classe `Arma` (già scritta), crea `Spada` (danno 10) e `Arco` (danno 6) che la estendono ridefinendo `danno()`.',
   '<?php\nclass Arma {\n    public function danno(): int {\n        return 1;\n    }\n\n    public function descrivi(): string {\n        return "danno " . $this->danno();\n    }\n}\n\nclass Spada extends Arma {\n    public function danno(): int {\n        return 10;\n    }\n}\n\nclass Arco extends Arma {\n    public function danno(): int {\n        return 6;\n    }\n}',
   'eq("spada", (new Spada())->danno(), 10);\neq("arco", (new Arco())->descrivi(), "danno 6");\ncheck("Spada è un\'Arma", new Spada() instanceof Arma);',
   ['`class Spada extends Arma { ... }`', '`descrivi` è ereditato.'],
   start='<?php\nclass Arma {\n    public function danno(): int {\n        return 1;\n    }\n\n    public function descrivi(): string {\n        return "danno " . $this->danno();\n    }\n}\n\n// scrivi qui Spada e Arco\n'),
 L('02-interface', 'Interfacce',
   """Un'**interfaccia** elenca i metodi che una classe **deve** avere. Una classe la rispetta con `implements`; classi diverse con la stessa interfaccia si usano allo stesso modo.

```php
interface Forma {
    public function area(): float;
}
class Quadrato implements Forma {
    public function __construct(private float $lato) {}
    public function area(): float { return $this->lato ** 2; }
}
```""",
   '<?php\ninterface Suono {\n    public function verso(): string;\n}\nclass Cane implements Suono {\n    public function verso(): string { return "bau"; }\n}\necho (new Cane())->verso() . "\\n";',
   'Data l\'interfaccia `Forma`, crea `Rettangolo(base, altezza)` e `Cerchio(raggio)` che la implementano, e la funzione `areaTotale(array $forme): float`.',
   '<?php\ninterface Forma {\n    public function area(): float;\n}\n\nclass Rettangolo implements Forma {\n    public function __construct(private float $base, private float $altezza) {}\n\n    public function area(): float {\n        return $this->base * $this->altezza;\n    }\n}\n\nclass Cerchio implements Forma {\n    public function __construct(private float $raggio) {}\n\n    public function area(): float {\n        return M_PI * $this->raggio ** 2;\n    }\n}\n\nfunction areaTotale(array $forme): float {\n    return array_sum(array_map(fn(Forma $f) => $f->area(), $forme));\n}',
   'eq("rettangolo", (new Rettangolo(2, 3))->area(), 6);\neq("totale", areaTotale([new Rettangolo(1, 1), new Cerchio(1)]), 1 + M_PI);\ncheck("implementa", new Cerchio(1) instanceof Forma, "Cerchio deve implementare Forma");',
   ['`class Rettangolo implements Forma`', 'Pi greco è `M_PI`.'],
   start='<?php\ninterface Forma {\n    public function area(): float;\n}\n\n// scrivi qui\n'),
 L('03-abstract', 'Classi astratte',
   """Una classe `abstract` non si crea con `new`: è una base. I suoi metodi `abstract` non hanno corpo e le sottoclassi **devono** scriverli.

```php
abstract class Nemico {
    public function __construct(public string $nome) {}
    abstract public function danno(): int;
    public function descrivi(): string {
        return "{$this->nome} fa {$this->danno()} danni";
    }
}
```""",
   '<?php\nabstract class Veicolo {\n    abstract public function ruote(): int;\n}\nclass Auto extends Veicolo {\n    public function ruote(): int { return 4; }\n}\necho (new Auto())->ruote() . "\\n";',
   'Data la classe astratta `Nemico` (già scritta), crea `Slime` (danno 2) e `Drago` (danno 30, ma 60 se il nome contiene `"Antico"`).',
   '<?php\nabstract class Nemico {\n    public function __construct(public string $nome) {}\n\n    abstract public function danno(): int;\n\n    public function descrivi(): string {\n        return "{$this->nome} fa {$this->danno()} danni";\n    }\n}\n\nclass Slime extends Nemico {\n    public function danno(): int {\n        return 2;\n    }\n}\n\nclass Drago extends Nemico {\n    public function danno(): int {\n        return str_contains($this->nome, "Antico") ? 60 : 30;\n    }\n}',
   'eq("slime", (new Slime("Blob"))->descrivi(), "Blob fa 2 danni");\neq("drago", (new Drago("Fumo"))->danno(), 30);\neq("antico", (new Drago("Drago Antico"))->danno(), 60);',
   ['`class Slime extends Nemico { public function danno(): int { return 2; } }`', 'Nel Drago usa `str_contains`.'],
   start='<?php\nabstract class Nemico {\n    public function __construct(public string $nome) {}\n\n    abstract public function danno(): int;\n\n    public function descrivi(): string {\n        return "{$this->nome} fa {$this->danno()} danni";\n    }\n}\n\n// scrivi qui Slime e Drago\n'),
 L('04-readonly', 'Proprietà immutabili: readonly',
   """Una proprietà `readonly` si assegna **una sola volta** (di solito nel costruttore) e poi non cambia più: tentare di modificarla dà errore.

```php
class Coordinate {
    public function __construct(
        public readonly float $lat,
        public readonly float $lon,
    ) {}
}
```

Per "cambiarla" si crea un **nuovo** oggetto.""",
   '<?php\nclass Id {\n    public function __construct(public readonly int $valore) {}\n}\n$i = new Id(7);\necho $i->valore . "\\n";',
   'Crea la classe `Prezzo` con `public readonly int $centesimi` e il metodo `conSconto(int $percentuale): Prezzo` che restituisce un **nuovo** Prezzo scontato (arrotondato con `intdiv`).',
   '<?php\nclass Prezzo {\n    public function __construct(public readonly int $centesimi) {}\n\n    public function conSconto(int $percentuale): Prezzo {\n        return new Prezzo(intdiv($this->centesimi * (100 - $percentuale), 100));\n    }\n}',
   '$p = new Prezzo(1000);\n$s = $p->conSconto(25);\neq("scontato", $s->centesimi, 750);\neq("originale", $p->centesimi, 1000);\ncheck("readonly", (new ReflectionProperty("Prezzo", "centesimi"))->isReadOnly(), "centesimi deve essere readonly");',
   ['`public readonly int $centesimi` nel costruttore.', 'Restituisci `new Prezzo(...)`.']),
 L('05-enum', 'Enumerazioni: enum',
   """Un `enum` elenca un insieme fisso di valori possibili. Gli enum "backed" hanno anche un valore (stringa o intero) e possono avere metodi:

```php
enum Seme: string {
    case Cuori = "C";
    case Picche = "P";

    public function colore(): string {
        return match ($this) {
            Seme::Cuori => "rosso",
            Seme::Picche => "nero",
        };
    }
}
Seme::from("C");   // Seme::Cuori
```""",
   '<?php\nenum Livello: int {\n    case Facile = 1;\n    case Difficile = 3;\n}\necho Livello::Difficile->value . "\\n";',
   'Crea `enum Rarita: string` con i casi `Comune = "comune"`, `Raro = "raro"`, `Epico = "epico"` e il metodo `valore(): int` (1, 5, 20).',
   '<?php\nenum Rarita: string {\n    case Comune = "comune";\n    case Raro = "raro";\n    case Epico = "epico";\n\n    public function valore(): int {\n        return match ($this) {\n            Rarita::Comune => 1,\n            Rarita::Raro => 5,\n            Rarita::Epico => 20,\n        };\n    }\n}',
   'eq("comune", Rarita::Comune->valore(), 1);\neq("da stringa", Rarita::from("epico")->valore(), 20);\neq("valore", Rarita::Raro->value, "raro");',
   ['`enum Rarita: string { case Comune = "comune"; ... }`', 'Nel metodo `match ($this)`.']),
], B('Boss: la gilda degli eroi', 'La gilda organizza gli eroi con interfacce, enum e classi astratte.', [
   ('Crea `enum Classe: string` (`Guerriero = "guerriero"`, `Mago = "mago"`) e l\'interfaccia `Descrivibile` con `descrivi(): string`.', 'eq("enum", Classe::from("mago"), Classe::Mago);\ncheck("interfaccia", interface_exists("Descrivibile"), "serve l\'interfaccia Descrivibile");', ['`enum Classe: string { case Guerriero = "guerriero"; ... }`', '`interface Descrivibile { public function descrivi(): string; }`']),
   ('Crea la classe astratta `Membro implements Descrivibile` con costruttore promosso `(public readonly string $nome, public readonly Classe $classe)`, il metodo astratto `forza(): int` e `descrivi()` che restituisce `"Ada (mago) forza 7"`. Poi `Recluta extends Membro` (forza 3) e `Veterano extends Membro` (forza 10).', 'eq("recluta", (new Recluta("Ada", Classe::Mago))->descrivi(), "Ada (mago) forza 3");\neq("veterano", (new Veterano("Bob", Classe::Guerriero))->forza(), 10);', ['`{$this->classe->value}` dà "mago".', 'Due sottoclassi con il loro `forza()`.']),
   ('Scrivi `perClasse(array $membri): array`: un array associativo valore della classe → somma delle forze.', 'eq("per classe", perClasse([new Recluta("A", Classe::Mago), new Veterano("B", Classe::Mago), new Recluta("C", Classe::Guerriero)]), ["mago" => 13, "guerriero" => 3]);', ['`$k = $m->classe->value;`', '`$r[$k] = ($r[$k] ?? 0) + $m->forza();`']),
 ], '<?php\nenum Classe: string {\n    case Guerriero = "guerriero";\n    case Mago = "mago";\n}\n\ninterface Descrivibile {\n    public function descrivi(): string;\n}\n\nabstract class Membro implements Descrivibile {\n    public function __construct(public readonly string $nome, public readonly Classe $classe) {}\n\n    abstract public function forza(): int;\n\n    public function descrivi(): string {\n        return "{$this->nome} ({$this->classe->value}) forza {$this->forza()}";\n    }\n}\n\nclass Recluta extends Membro {\n    public function forza(): int {\n        return 3;\n    }\n}\n\nclass Veterano extends Membro {\n    public function forza(): int {\n        return 10;\n    }\n}\n\nfunction perClasse(array $membri): array {\n    $r = [];\n    foreach ($membri as $m) {\n        $k = $m->classe->value;\n        $r[$k] = ($r[$k] ?? 0) + $m->forza();\n    }\n    return $r;\n}'))

# ------------------------------------------------------------ 10
sec('Errori e JSON', 'try/catch, throw, eccezioni personalizzate, finally, JSON, operatore ?->', [
 L('01-try', 'Gestire gli errori: try/catch',
   """Se un'operazione può fallire, mettila in un `try`: l'errore (eccezione) viene "catturato" dal `catch` invece di fermare il programma.

```php
try {
    $r = intdiv(10, 0);
} catch (DivisionByZeroError $e) {
    echo "Errore: " . $e->getMessage();
}
```""",
   '<?php\ntry {\n    echo intdiv(1, 0);\n} catch (DivisionByZeroError $e) {\n    echo "impossibile\\n";\n}',
   'Definisci `dividi(int $a, int $b): ?int`: restituisce `intdiv($a, $b)`, oppure `null` se `$b` è zero (cattura `DivisionByZeroError`).',
   '<?php\nfunction dividi(int $a, int $b): ?int {\n    try {\n        return intdiv($a, $b);\n    } catch (DivisionByZeroError $e) {\n        return null;\n    }\n}',
   'eq("ok", dividi(17, 5), 3);\neq("zero", dividi(1, 0), null);',
   ['Metti il `return intdiv(...)` nel `try`.', 'Nel `catch (DivisionByZeroError $e)` restituisci `null`.']),
 L('02-throw', 'Lanciare un errore: throw',
   """Anche tu puoi **lanciare** un'eccezione quando i dati non vanno bene:

```php
function impostaEta(int $eta): int {
    if ($eta < 0) {
        throw new InvalidArgumentException("età negativa");
    }
    return $eta;
}
```""",
   '<?php\ntry {\n    throw new Exception("qualcosa non va");\n} catch (Exception $e) {\n    echo $e->getMessage() . "\\n";\n}',
   'Definisci `preleva(int $saldo, int $importo): int`: il nuovo saldo, oppure lancia `InvalidArgumentException` con messaggio `"saldo insufficiente"` se l\'importo è troppo alto.',
   '<?php\nfunction preleva(int $saldo, int $importo): int {\n    if ($importo > $saldo) {\n        throw new InvalidArgumentException("saldo insufficiente");\n    }\n    return $saldo - $importo;\n}',
   'eq("prelievo", preleva(100, 30), 70);\n$msg = null;\ntry {\n    preleva(10, 50);\n} catch (InvalidArgumentException $e) {\n    $msg = $e->getMessage();\n}\neq("eccezione", $msg, "saldo insufficiente");',
   ['`throw new InvalidArgumentException("saldo insufficiente");`', 'Altrimenti restituisci la differenza.']),
 L('03-personalizzate', 'Eccezioni personalizzate',
   """Puoi creare i tuoi tipi di eccezione estendendo `Exception`, e catturarli separatamente:

```php
class PozioneFinita extends Exception {}

try {
    throw new PozioneFinita("borsa vuota");
} catch (PozioneFinita $e) {
    echo "compra pozioni!";
}
```""",
   '<?php\nclass TroppoCaldo extends Exception {}\ntry {\n    throw new TroppoCaldo("40 gradi");\n} catch (TroppoCaldo $e) {\n    echo "errore: " . $e->getMessage() . "\\n";\n}',
   'Crea l\'eccezione `ManaInsufficiente` e la funzione `lancia(int $mana, int $costo): int` che restituisce il mana rimasto o lancia `ManaInsufficiente`.',
   '<?php\nclass ManaInsufficiente extends Exception {}\n\nfunction lancia(int $mana, int $costo): int {\n    if ($costo > $mana) {\n        throw new ManaInsufficiente("mana insufficiente");\n    }\n    return $mana - $costo;\n}',
   'eq("lancio", lancia(20, 5), 15);\n$preso = false;\ntry {\n    lancia(3, 10);\n} catch (ManaInsufficiente $e) {\n    $preso = true;\n}\ncheck("eccezione giusta", $preso, "deve lanciare ManaInsufficiente");\ncheck("è un\'Exception", is_subclass_of("ManaInsufficiente", "Exception"));',
   ['`class ManaInsufficiente extends Exception {}`', '`throw new ManaInsufficiente(...)`']),
 L('04-finally', 'Sempre e comunque: finally',
   """`finally` si esegue **sempre**, che ci sia un errore o no:

```php
try {
    rischioso();
} catch (Exception $e) {
    echo "errore";
} finally {
    echo "fine";
}
```""",
   '<?php\ntry {\n    echo "provo\\n";\n} finally {\n    echo "fine\\n";\n}',
   'Definisci `prova(callable $f, array &$registro): mixed`: esegue `$f()`; aggiunge a `$registro` `"ok"` o `"errore"` (se lancia una `Exception`) e **sempre** `"fine"`. Restituisce il risultato o `null`. (`&` vuol dire che l\'array passato viene modificato.)',
   '<?php\nfunction prova(callable $f, array &$registro): mixed {\n    $r = null;\n    try {\n        $r = $f();\n        $registro[] = "ok";\n    } catch (Exception $e) {\n        $registro[] = "errore";\n    } finally {\n        $registro[] = "fine";\n    }\n    return $r;\n}',
   '$reg = [];\neq("valido", prova(fn() => 5, $reg), 5);\neq("registro ok", $reg, ["ok", "fine"]);\n$reg2 = [];\neq("errore", prova(function () { throw new Exception("x"); }, $reg2), null);\neq("registro errore", $reg2, ["errore", "fine"]);',
   ['"ok" dopo `$f()` nel `try`, "errore" nel `catch`.', '"fine" nel `finally`.']),
 L('05-json', 'JSON',
   """**JSON** è il formato di testo per scambiare dati:

```php
$testo = json_encode(["nome" => "Ada", "lv" => 3]);   // {"nome":"Ada","lv":3}
$dati = json_decode($testo, true);                      // true = array associativo
```

Con il flag `JSON_THROW_ON_ERROR`, un JSON non valido lancia `JsonException`.""",
   '<?php\n$s = json_encode([1, 2]);\necho $s . " " . count(json_decode($s, true)) . "\\n";',
   'Definisci `caricaSalvataggio(string $testo): array`: decodifica il JSON in array; se non è valido restituisce `["livello" => 1]`.',
   '<?php\nfunction caricaSalvataggio(string $testo): array {\n    try {\n        return json_decode($testo, true, 512, JSON_THROW_ON_ERROR);\n    } catch (JsonException $e) {\n        return ["livello" => 1];\n    }\n}',
   'eq("valido", caricaSalvataggio(\'{"livello":7}\'), ["livello" => 7]);\neq("rotto", caricaSalvataggio("{livello"), ["livello" => 1]);',
   ['`json_decode($testo, true, 512, JSON_THROW_ON_ERROR)` in un `try`.', 'Cattura `JsonException`.']),
 L('06-nullsafe', 'L\'operatore ?->',
   """`$a?->b` è come `$a->b`, ma se `$a` è `null` dà `null` invece di un errore. Utile con dati che possono mancare:

```php
$citta = $utente?->indirizzo?->citta ?? "sconosciuta";
```""",
   '<?php\nclass U {\n    public function __construct(public string $nome) {}\n}\n$u = null;\necho ($u?->nome ?? "ospite") . "\\n";',
   'Data la classe `Giocatore` (con una `?Gilda $gilda` che può mancare), definisci `nomeGilda(?Giocatore $g): string` che restituisce il nome della gilda o `"nessuna"`, usando `?->` e `??`.',
   '<?php\nclass Gilda {\n    public function __construct(public string $nome) {}\n}\n\nclass Giocatore {\n    public function __construct(public ?Gilda $gilda = null) {}\n}\n\nfunction nomeGilda(?Giocatore $g): string {\n    return $g?->gilda?->nome ?? "nessuna";\n}',
   'eq("con gilda", nomeGilda(new Giocatore(new Gilda("Draghi"))), "Draghi");\neq("senza gilda", nomeGilda(new Giocatore()), "nessuna");\neq("senza giocatore", nomeGilda(null), "nessuna");',
   ['`$g?->gilda?->nome`', 'Poi `?? "nessuna"`.'],
   start='<?php\nclass Gilda {\n    public function __construct(public string $nome) {}\n}\n\nclass Giocatore {\n    public function __construct(public ?Gilda $gilda = null) {}\n}\n\n// scrivi qui nomeGilda\n'),
], B('Boss: il Re Spettro dei server', 'L\'ultimo boss di PHP: una piccola API che riceve JSON e risponde in JSON.', [
   ('Crea l\'eccezione `RichiestaNonValida` e `leggiRichiesta(string $json): array`: decodifica il JSON; se non è valido **o** manca la chiave `"azione"`, lancia `RichiestaNonValida`.', 'eq("valida", leggiRichiesta(\'{"azione":"somma","numeri":[1,2]}\')["azione"], "somma");\n$e1 = false;\ntry { leggiRichiesta("{rotto"); } catch (RichiestaNonValida $e) { $e1 = true; }\ncheck("json rotto", $e1, "JSON non valido → RichiestaNonValida");\n$e2 = false;\ntry { leggiRichiesta(\'{"x":1}\'); } catch (RichiestaNonValida $e) { $e2 = true; }\ncheck("senza azione", $e2, "manca azione → RichiestaNonValida");', ['Cattura `JsonException` e rilancia `RichiestaNonValida`.', '`if (!isset($dati["azione"]))`']),
   ('Scrivi `esegui(array $r): int|float` con `match` sull\'azione: `"somma"` → somma dei numeri, `"massimo"` → il massimo; altrimenti lancia `RichiestaNonValida`.', 'eq("somma", esegui(["azione" => "somma", "numeri" => [1, 2, 3]]), 6);\neq("massimo", esegui(["azione" => "massimo", "numeri" => [4, 9]]), 9);\n$e3 = false;\ntry { esegui(["azione" => "vola", "numeri" => []]); } catch (RichiestaNonValida $e) { $e3 = true; }\ncheck("azione sconosciuta", $e3);', ['`match ($r["azione"]) { "somma" => array_sum(...), ... }`', 'Nel `default` puoi scrivere `throw new RichiestaNonValida(...)` (in PHP 8 throw è un\'espressione).']),
   ('Scrivi `rispondi(string $json): string`: restituisce il JSON `{"ok":true,"risultato":N}` oppure, per qualsiasi `RichiestaNonValida`, `{"ok":false}`.', 'eq("ok", rispondi(\'{"azione":"somma","numeri":[2,3]}\'), \'{"ok":true,"risultato":5}\');\neq("errore", rispondi("boh"), \'{"ok":false}\');', ['`try { ... } catch (RichiestaNonValida $e) { ... }`', '`json_encode(["ok" => true, "risultato" => $n])`']),
 ], '<?php\nclass RichiestaNonValida extends Exception {}\n\nfunction leggiRichiesta(string $json): array {\n    try {\n        $dati = json_decode($json, true, 512, JSON_THROW_ON_ERROR);\n    } catch (JsonException $e) {\n        throw new RichiestaNonValida("json non valido");\n    }\n    if (!is_array($dati) || !isset($dati["azione"])) {\n        throw new RichiestaNonValida("manca azione");\n    }\n    return $dati;\n}\n\nfunction esegui(array $r): int|float {\n    return match ($r["azione"]) {\n        "somma" => array_sum($r["numeri"]),\n        "massimo" => max($r["numeri"]),\n        default => throw new RichiestaNonValida("azione sconosciuta"),\n    };\n}\n\nfunction rispondi(string $json): string {\n    try {\n        return json_encode(["ok" => true, "risultato" => esegui(leggiRichiesta($json))]);\n    } catch (RichiestaNonValida $e) {\n        return json_encode(["ok" => false]);\n    }\n}'))
