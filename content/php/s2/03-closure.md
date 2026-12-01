---
title: Closure e use
type: bug
xp: 30
---

# Spiegazione
In PHP le funzioni anonime **non** vedono automaticamente le variabili esterne: bisogna importarle con `use`:

```php
<?php
$sconto = 0.1;
$applica = function ($prezzo) use ($sconto) {
    return $prezzo * (1 - $sconto);
};
```

- `use ($x)` copia il valore **al momento della creazione**
- `use (&$x)` lo prende per **riferimento**: le modifiche dentro la funzione si vedono fuori
- le arrow function `fn() => ...` importano automaticamente le variabili (in sola lettura)

# Esempio
```php
<?php
$totale = 0;
$aggiungi = function ($n) use (&$totale) { $totale += $n; };
$aggiungi(5);
echo $totale;   // 5
```

# Esercizio
`creaContatore()` deve restituire una funzione che a ogni chiamata restituisce il numero successivo (1, 2, 3…). `moltiplicatoreDi($k)` deve restituire una funzione che moltiplica per `$k`. Correggi i bug.

# Codice
```php
<?php
function creaContatore(): callable {
    $n = 0;
    return function () use ($n) {
        $n++;
        return $n;
    };
}

function moltiplicatoreDi(int $k): callable {
    return function ($x) {
        return $x * $k;
    };
}
```

# Test
```php
$c = creaContatore();
eq("prima chiamata", $c(), 1);
eq("seconda chiamata", $c(), 2);
$c2 = creaContatore();
eq("contatore separato", $c2(), 1);
$triplo = moltiplicatoreDi(3);
eq("triplo", $triplo(7), 21);
```

# Suggerimenti
1. Con `use ($n)` la funzione riceve una **copia**: per conservare il conteggio tra le chiamate serve `use (&$n)`.
2. Nella seconda funzione `$k` non è importata: aggiungi `use ($k)` (oppure usa un'arrow function).

# Soluzione
```php
<?php
function creaContatore(): callable {
    $n = 0;
    return function () use (&$n) {
        $n++;
        return $n;
    };
}

function moltiplicatoreDi(int $k): callable {
    return function ($x) use ($k) {
        return $x * $k;
    };
}
```
