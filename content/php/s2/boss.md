---
title: "Boss: il guardiano del ponte"
type: boss
xp: 120
---

# Spiegazione
Il guardiano fa passare solo chi rispetta le regole.

# Esempio
```php
<?php
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```php
<?php
// scrivi qui
```

# Fase 1
Scrivi `pedaggio($eta)`: 0 sotto i 10 anni, 5 dai 10 ai 64, 2 dai 65 in su.

# Test 1
```php
eq("bambino", pedaggio(6), 0);
eq("adulto", pedaggio(30), 5);
eq("10 anni", pedaggio(10), 5);
eq("anziano", pedaggio(70), 2);
```

# Suggerimenti 1
1. `if ($eta < 10) return 0;`
2. Poi `elseif ($eta < 65)`.

# Fase 2
Scrivi `puoPassare($eta, $monete)`: vero se le monete bastano.

# Test 2
```php
eq("bastano", puoPassare(30, 5), true);
eq("non bastano", puoPassare(30, 4), false);
```

# Suggerimenti 2
1. Usa `pedaggio($eta)`.
2. `return $monete >= pedaggio($eta);`

# Fase 3
Scrivi `messaggio($eta, $monete)`: `"Passa pure"` oppure `"Ti mancano N monete"`.

# Test 3
```php
eq("passa", messaggio(30, 9), "Passa pure");
eq("mancano", messaggio(30, 2), "Ti mancano 3 monete");
```

# Suggerimenti 3
1. Un ternario o un if.
2. Calcola prima `$manca = pedaggio($eta) - $monete;`.

# Suggerimenti
1. `if ($eta < 10) return 0;`
2. Poi `elseif ($eta < 65)`.

# Soluzione
```php
<?php
function pedaggio($eta) {
    if ($eta < 10) {
        return 0;
    } elseif ($eta < 65) {
        return 5;
    }
    return 2;
}

function puoPassare($eta, $monete) {
    return $monete >= pedaggio($eta);
}

function messaggio($eta, $monete) {
    $manca = pedaggio($eta) - $monete;
    return puoPassare($eta, $monete) ? "Passa pure" : "Ti mancano {$manca} monete";
}
```
