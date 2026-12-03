---
title: "Boss: lo scriba delle pergamene"
type: boss
xp: 120
---

# Spiegazione
Lo scriba corregge pergamene.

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
Scrivi `acronimo(string $frase): string`: le iniziali maiuscole delle parole.

# Test 1
```php
eq("PNG", acronimo("portable network graphics"), "PNG");
```

# Suggerimenti 1
1. `explode(" ", $frase)` e prendi `$p[0]`.
2. Alla fine `strtoupper`.

# Fase 2
Scrivi `palindroma(string $s): bool`: vera se, senza spazi e in minuscolo, si legge uguale al contrario (`strrev` rovescia una stringa).

# Test 2
```php
eq("anna", palindroma("Anna"), true);
eq("frase", palindroma("I topi non avevano nipoti"), true);
eq("no", palindroma("pixel"), false);
```

# Suggerimenti 2
1. `$p = strtolower(str_replace(" ", "", $s));`
2. `return $p === strrev($p);`

# Fase 3
Scrivi `parolaPiuLunga(string $frase): string` (a parità, la prima).

# Test 3
```php
eq("lunga", parolaPiuLunga("il drago dormiva sereno"), "dormiva");
eq("parità", parolaPiuLunga("re su"), "re");
```

# Suggerimenti 3
1. Scorri le parole tenendo la migliore.
2. Aggiorna solo se `strlen($p) > strlen($migliore)`.

# Suggerimenti
1. `explode(" ", $frase)` e prendi `$p[0]`.
2. Alla fine `strtoupper`.

# Soluzione
```php
<?php
function acronimo(string $frase): string {
    $r = "";
    foreach (explode(" ", $frase) as $p) {
        $r .= $p[0];
    }
    return strtoupper($r);
}

function palindroma(string $s): bool {
    $p = strtolower(str_replace(" ", "", $s));
    return $p === strrev($p);
}

function parolaPiuLunga(string $frase): string {
    $migliore = "";
    foreach (explode(" ", $frase) as $p) {
        if (strlen($p) > strlen($migliore)) {
            $migliore = $p;
        }
    }
    return $migliore;
}
```
