---
title: "Più casi: elseif"
type: code
xp: 25
---

# Spiegazione
`elseif` aggiunge altri casi, controllati in ordine:

```php
if ($voto >= 9) {
    $g = "ottimo";
} elseif ($voto >= 6) {
    $g = "sufficiente";
} else {
    $g = "insufficiente";
}
```

# Esempio
```php
<?php
$t = 18;
if ($t > 25) {
    echo "caldo\n";
} elseif ($t > 15) {
    echo "mite\n";
} else {
    echo "freddo\n";
}
```

# Esercizio
Completa `rango($punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```php
<?php
function rango($punti) {
    // scrivi qui
}
```

# Test
```php
eq("95", rango(95), "oro");
eq("70", rango(70), "argento");
eq("55", rango(55), "bronzo");
eq("10", rango(10), "nessuno");
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. `elseif` è una parola sola.

# Soluzione
```php
<?php
function rango($punti) {
    if ($punti >= 90) {
        return "oro";
    } elseif ($punti >= 70) {
        return "argento";
    } elseif ($punti >= 50) {
        return "bronzo";
    } else {
        return "nessuno";
    }
}
```
