---
title: "Sommare in un ciclo"
type: code
xp: 25
---

# Spiegazione
Un **accumulatore** parte da 0 e cresce a ogni giro:

```php
$totale = 0;
for ($n = 1; $n <= 3; $n++) {
    $totale += $n;
}
```

# Esempio
```php
<?php
$p = 1;
for ($n = 1; $n <= 4; $n++) {
    $p *= $n;
}
echo $p . "\n";
```

# Esercizio
Completa `sommaFino($n)`: la somma dei numeri da 1 a `$n` con un ciclo.

# Codice
```php
<?php
function sommaFino($n) {
    // scrivi qui
}
```

# Test
```php
eq("fino a 4", sommaFino(4), 10);
eq("fino a 100", sommaFino(100), 5050);
eq("fino a 0", sommaFino(0), 0);
```

# Suggerimenti
1. Parti da `$totale = 0;`.
2. Il ciclo va da 1 a `$n` compreso.

# Soluzione
```php
<?php
function sommaFino($n) {
    $totale = 0;
    for ($i = 1; $i <= $n; $i++) {
        $totale += $i;
    }
    return $totale;
}
```
