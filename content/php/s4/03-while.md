---
title: "Finché è vero: while"
type: code
xp: 25
---

# Spiegazione
`while` ripete finché la condizione è vera:

```php
$vite = 3;
while ($vite > 0) {
    $vite--;
}
```

# Esempio
```php
<?php
$n = 1;
while ($n < 100) {
    $n *= 2;
}
echo $n . "\n";
```

# Esercizio
Completa `anniPerRaddoppio($soldi)`: ogni anno i soldi crescono del 10% (`$soldi *= 1.1`); quanti anni servono per arrivare almeno al doppio?

# Codice
```php
<?php
function anniPerRaddoppio($soldi) {
    // scrivi qui
}
```

# Test
```php
eq("da 100", anniPerRaddoppio(100), 8);
eq("da 1", anniPerRaddoppio(1), 8);
```

# Suggerimenti
1. Salva l'obiettivo prima del ciclo.
2. Nel `while` aumenta i soldi e conta gli anni.

# Soluzione
```php
<?php
function anniPerRaddoppio($soldi) {
    $obiettivo = $soldi * 2;
    $anni = 0;
    while ($soldi < $obiettivo) {
        $soldi *= 1.1;
        $anni++;
    }
    return $anni;
}
```
