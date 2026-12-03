---
title: "Funzioni freccia: fn"
type: code
xp: 25
---

# Spiegazione
Le **arrow function** `fn` sono funzioni brevi di una sola espressione, che vedono le variabili intorno:

```php
$doppio = fn($n) => $n * 2;
echo $doppio(4);   // 8

$k = 3;
$perK = fn($n) => $n * $k;   // usa $k da fuori
```

# Esempio
```php
<?php
$quadrato = fn($x) => $x * $x;
echo $quadrato(9) . "\n";
```

# Esercizio
Crea la funzione `moltiplicatore(int $k)` che **restituisce** una funzione freccia che moltiplica per `$k`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
$triplo = moltiplicatore(3);
eq("triplo", $triplo(5), 15);
eq("doppio", moltiplicatore(2)(7), 14);
```

# Suggerimenti
1. `return fn($x) => $x * $k;`
2. La freccia "ricorda" `$k`.

# Soluzione
```php
<?php
function moltiplicatore(int $k) {
    return fn($x) => $x * $k;
}
```
