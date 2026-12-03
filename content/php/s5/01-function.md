---
title: "Definire una funzione"
type: code
xp: 25
---

# Spiegazione
Una funzione si definisce con `function` e **restituisce** un valore con `return`:

```php
function doppio($n) {
    return $n * 2;
}
echo doppio(5);   // 10
```

# Esempio
```php
<?php
function area($b, $h) {
    return $b * $h;
}
echo area(3, 4) . "\n";
```

# Esercizio
Definisci `media($a, $b)` che restituisce la media dei due numeri.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("4 e 6", media(4, 6), 5);
eq("1 e 2", media(1, 2), 1.5);
```

# Suggerimenti
1. Somma e dividi per 2, con le parentesi.
2. `return ($a + $b) / 2;`

# Soluzione
```php
<?php
function media($a, $b) {
    return ($a + $b) / 2;
}
```
