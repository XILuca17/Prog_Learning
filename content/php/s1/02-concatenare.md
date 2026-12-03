---
title: "Unire testo: il punto"
type: code
xp: 25
---

# Spiegazione
In PHP il testo si unisce con il **punto** `.` (non con il `+`!). I numeri si scrivono senza virgolette e si possono calcolare:

```php
echo "Punti: " . (40 + 2) . "\n";   // Punti: 42
```

# Esempio
```php
<?php
echo "Oro: " . 25 * 2 . "\n";
```

# Esercizio
Stampa `Risultato: 96` unendo il testo `Risultato: ` con il **calcolo** di `12 * 8`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
check("stampa Risultato: 96", trim($OUTPUT) === "Risultato: 96", "atteso: Risultato: 96");
check("calcolato", !str_contains(file_get_contents(__DIR__ . "/main.php"), "96"), "il 96 va calcolato, non scritto a mano");
```

# Suggerimenti
1. Il punto unisce: `"Risultato: " . (12 * 8)`.
2. Le parentesi attorno al calcolo lo rendono più chiaro.

# Soluzione
```php
<?php
echo "Risultato: " . (12 * 8) . "\n";
```
