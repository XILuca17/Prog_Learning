---
title: Funzioni per le stringhe
type: predict
xp: 25
---

# Spiegazione
PHP ha tantissime funzioni per le stringhe:

| Funzione | Cosa fa |
|---|---|
| `strlen($s)` | lunghezza in byte |
| `mb_strlen($s)` | lunghezza in caratteri (con accenti) |
| `explode(",", $s)` | divide in un array |
| `implode("-", $a)` | unisce un array |
| `str_contains($s, "x")` | contiene? (PHP 8) |
| `substr($s, 1, 3)` | pezzo di stringa |
| `str_pad("7", 3, "0", STR_PAD_LEFT)` | "007" |
| `sprintf("%05.1f", 3.14159)` | formattazione: "003.1" |
| `ucwords("ciao mondo")` | "Ciao Mondo" |

# Esempio
```php
<?php
$csv = "Ada,Bob,Cid";
$nomi = explode(",", $csv);
echo count($nomi), " ", implode(" & ", $nomi), "\n";   // 3 Ada & Bob & Cid
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```php
<?php
$frase = "il drago dorme";
echo ucwords($frase), "\n";
$parole = explode(" ", $frase);
echo count($parole), " ", strtoupper($parole[1]), "\n";
echo str_pad("42", 5, "*", STR_PAD_LEFT), "\n";
echo sprintf("%s ha %d anni e %.2f euro", "Ada", 36, 9.5), "\n";
echo substr("programmare", 3, 4), " ", var_export(str_contains($frase, "drago"), true), "\n";
```

# Suggerimenti
1. `ucwords` rende maiuscola la prima lettera di ogni parola.
2. `str_pad` aggiunge asterischi a **sinistra** fino a 5 caratteri.
3. `substr("programmare", 3, 4)` parte dalla posizione 3 (la quarta lettera) e prende 4 caratteri; `var_export(true, true)` restituisce la stringa `true`.

# Soluzione
```
Il Drago Dorme
3 DRAGO
***42
Ada ha 36 anni e 9.50 euro
gram true
```
