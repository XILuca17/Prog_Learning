---
title: "Selezionare: array_filter"
type: code
xp: 25
---

# Spiegazione
`array_filter(array, funzione)` tiene gli elementi per cui la funzione dà `true`. Attenzione: **mantiene le chiavi originali**; per ricominciare da 0 si usa `array_values`.

```php
$pari = array_values(array_filter([1, 2, 3, 4], fn($n) => $n % 2 === 0));   // [2, 4]
```

# Esempio
```php
<?php
$v = [4, 7, 9];
echo count(array_filter($v, fn($x) => $x >= 6)) . "\n";
```

# Esercizio
Definisci `sopraMedia(array $numeri): array`: i numeri maggiori della media (con indici da 0).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("sopra", sopraMedia([1, 5, 9, 3]), [5, 9]);
```

# Suggerimenti
1. `array_sum($numeri) / count($numeri)` è la media.
2. Avvolgi con `array_values` per riavere gli indici 0, 1, …

# Soluzione
```php
<?php
function sopraMedia(array $numeri): array {
    $media = array_sum($numeri) / count($numeri);
    return array_values(array_filter($numeri, fn($n) => $n > $media));
}
```
