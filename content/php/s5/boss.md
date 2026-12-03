---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni tipizzate.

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
Scrivi `celsiusAFahrenheit(float $c): float` (F = C × 9 / 5 + 32).

# Test 1
```php
eq("0", celsiusAFahrenheit(0), 32);
eq("100", celsiusAFahrenheit(100), 212);
```

# Suggerimenti 1
1. `return $c * 9 / 5 + 32;`
2. Tipi `float`.

# Fase 2
Scrivi `descrivi(float $c, string $unita = "C"): string` → `"20 C"` o, con `"F"`, `"68 F"`.

# Test 2
```php
eq("celsius", descrivi(20), "20 C");
eq("fahrenheit", descrivi(20, "F"), "68 F");
```

# Suggerimenti 2
1. Se `$unita === "F"` converti.
2. Interpolazione con il valore.

# Fase 3
Scrivi `converti(array $lista, callable $f): array` che applica `$f` a ogni elemento (con un ciclo).

# Test 3
```php
eq("converte", converti([0, 100], fn($c) => celsiusAFahrenheit($c)), [32, 212]);
```

# Suggerimenti 3
1. `foreach ($lista as $x) { $r[] = $f($x); }`
2. Il tipo per una funzione è `callable`.

# Suggerimenti
1. `return $c * 9 / 5 + 32;`
2. Tipi `float`.

# Soluzione
```php
<?php
function celsiusAFahrenheit(float $c): float {
    return $c * 9 / 5 + 32;
}

function descrivi(float $c, string $unita = "C"): string {
    if ($unita === "F") {
        return celsiusAFahrenheit($c) . " F";
    }
    return "{$c} C";
}

function converti(array $lista, callable $f): array {
    $r = [];
    foreach ($lista as $x) {
        $r[] = $f($x);
    }
    return $r;
}
```
