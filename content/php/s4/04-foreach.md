---
title: "Scorrere un array: foreach"
type: code
xp: 25
---

# Spiegazione
`foreach` passa per ogni elemento di un array:

```php
foreach ($zaino as $oggetto) {
    echo "$oggetto\n";
}
```

# Esempio
```php
<?php
$voti = [7, 9, 6];
$somma = 0;
foreach ($voti as $v) {
    $somma += $v;
}
echo $somma . "\n";
```

# Esercizio
Completa `contaSopra($numeri, $soglia)`: quanti numeri sono maggiori della soglia, con un `foreach`.

# Codice
```php
<?php
function contaSopra($numeri, $soglia) {
    // scrivi qui
}
```

# Test
```php
eq("sopra 5", contaSopra([3, 7, 9, 5], 5), 2);
eq("vuoto", contaSopra([], 1), 0);
```

# Suggerimenti
1. `foreach ($numeri as $n)`
2. Conta con `$c++` quando `$n > $soglia`.

# Soluzione
```php
<?php
function contaSopra($numeri, $soglia) {
    $c = 0;
    foreach ($numeri as $n) {
        if ($n > $soglia) {
            $c++;
        }
    }
    return $c;
}
```
