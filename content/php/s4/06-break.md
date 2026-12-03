---
title: "Uscire o saltare: break e continue"
type: code
xp: 25
---

# Spiegazione
- `break` esce dal ciclo
- `continue` salta al giro successivo

# Esempio
```php
<?php
foreach ([1, 2, 3, 4, 5] as $n) {
    if ($n === 4) break;
    if ($n % 2 === 0) continue;
    echo $n . "\n";
}
```

# Esercizio
Completa `primoMultiplo($numeri, $k)`: il primo numero multiplo di `$k`, oppure `null`. Fermati appena lo trovi.

# Codice
```php
<?php
function primoMultiplo($numeri, $k) {
    // scrivi qui
}
```

# Test
```php
eq("multiplo di 7", primoMultiplo([3, 14, 21], 7), 14);
eq("nessuno", primoMultiplo([1, 2, 4], 3), null);
```

# Suggerimenti
1. `break` dopo aver salvato il numero.
2. Oppure `return $n;` direttamente nel ciclo.

# Soluzione
```php
<?php
function primoMultiplo($numeri, $k) {
    $trovato = null;
    foreach ($numeri as $n) {
        if ($n % $k === 0) {
            $trovato = $n;
            break;
        }
    }
    return $trovato;
}
```
