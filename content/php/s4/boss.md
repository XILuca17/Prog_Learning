---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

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
Scrivi `pariFino($n)`: l'array dei pari da 2 a `$n` compreso.

# Test 1
```php
eq("fino a 10", pariFino(10), [2, 4, 6, 8, 10]);
eq("fino a 1", pariFino(1), []);
```

# Suggerimenti 1
1. Un `for` che parte da 2 e sale di 2.
2. `$r[] = $i;`

# Fase 2
Scrivi `scale($piani)`: quante scale servono se ognuna sale 3 piani. Usa un `while`.

# Test 2
```php
eq("10 piani", scale(10), 4);
eq("9 piani", scale(9), 3);
eq("0", scale(0), 0);
```

# Suggerimenti 2
1. `$saliti = 0; $n = 0;`
2. `while ($saliti < $piani)`

# Fase 3
Scrivi `riepilogo($piani)`: riceve `["nome piano" => abitanti]` e restituisce la stringa `"A:3, B:0"` (coppie separate da virgola e spazio).

# Test 3
```php
eq("riepilogo", riepilogo(["A" => 3, "B" => 0]), "A:3, B:0");
eq("vuoto", riepilogo([]), "");
```

# Suggerimenti 3
1. Raccogli le parti in un array con `foreach ($piani as $nome => $n)`.
2. Poi `implode(", ", $parti)`.

# Suggerimenti
1. Un `for` che parte da 2 e sale di 2.
2. `$r[] = $i;`

# Soluzione
```php
<?php
function pariFino($n) {
    $r = [];
    for ($i = 2; $i <= $n; $i += 2) {
        $r[] = $i;
    }
    return $r;
}

function scale($piani) {
    $saliti = 0;
    $n = 0;
    while ($saliti < $piani) {
        $saliti += 3;
        $n++;
    }
    return $n;
}

function riepilogo($piani) {
    $parti = [];
    foreach ($piani as $nome => $n) {
        $parti[] = "{$nome}:{$n}";
    }
    return implode(", ", $parti);
}
```
