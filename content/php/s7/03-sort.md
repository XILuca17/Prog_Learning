---
title: "Ordinare: sort e rsort"
type: code
xp: 25
---

# Spiegazione
- `sort($a)`: ordina crescente, **modificando** l'array
- `rsort($a)`: decrescente
- `asort` / `arsort`: per valore, mantenendo le chiavi
- `ksort`: per chiave

Le funzioni di ordinamento restituiscono `true`, non l'array!

# Esempio
```php
<?php
$n = [5, 20, 3];
sort($n);
echo implode(" ", $n) . "\n";
```

# Esercizio
Definisci `podio(array $punteggi): array`: i 3 punteggi più alti, dal più alto (`array_slice($a, 0, 3)` prende i primi 3).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("podio", podio([40, 90, 10, 70, 85]), [90, 85, 70]);
```

# Suggerimenti
1. `rsort($punteggi);` (l'array passato è una copia: l'originale non cambia).
2. Poi `array_slice($punteggi, 0, 3)`.

# Soluzione
```php
<?php
function podio(array $punteggi): array {
    rsort($punteggi);
    return array_slice($punteggi, 0, 3);
}
```
