---
title: "Altrimenti: else"
type: code
xp: 25
---

# Spiegazione
`else` dice cosa fare se la condizione è falsa:

```php
function parita($n) {
    if ($n % 2 === 0) {
        return "pari";
    } else {
        return "dispari";
    }
}
```

(Le funzioni le vedrai bene più avanti: per ora completa il corpo.)

# Esempio
```php
<?php
$eta = 15;
if ($eta >= 18) {
    echo "maggiorenne\n";
} else {
    echo "minorenne\n";
}
```

# Esercizio
Completa `segno($n)`: `"positivo"` se `$n` è maggiore di 0, altrimenti `"non positivo"`.

# Codice
```php
<?php
function segno($n) {
    // scrivi qui
}
```

# Test
```php
eq("5", segno(5), "positivo");
eq("-2", segno(-2), "non positivo");
eq("0", segno(0), "non positivo");
```

# Suggerimenti
1. La condizione è `$n > 0`.
2. Nei blocchi `return "positivo";` e `return "non positivo";`.

# Soluzione
```php
<?php
function segno($n) {
    if ($n > 0) {
        return "positivo";
    } else {
        return "non positivo";
    }
}
```
