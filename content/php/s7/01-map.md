---
title: "Trasformare: array_map"
type: code
xp: 25
---

# Spiegazione
`array_map(funzione, array)` crea un nuovo array applicando la funzione a ogni elemento:

```php
array_map(fn($n) => $n * 10, [1, 2, 3]);   // [10, 20, 30]
```

# Esempio
```php
<?php
echo implode(" ", array_map(fn($p) => $p * 2, [10, 20])) . "\n";
```

# Esercizio
Definisci `lunghezze(array $parole): array` con `array_map`: le lunghezze delle parole.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("lunghezze", lunghezze(["re", "drago", "elfo"]), [2, 5, 4]);
```

# Suggerimenti
1. `array_map(fn($p) => strlen($p), $parole)`
2. Attenzione: in `array_map` la funzione viene **prima** dell'array.

# Soluzione
```php
<?php
function lunghezze(array $parole): array {
    return array_map(fn($p) => strlen($p), $parole);
}
```
