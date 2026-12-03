---
title: "Combinare condizioni"
type: code
xp: 25
---

# Spiegazione
- `&&` (e): vere entrambe
- `||` (o): vera almeno una
- `!` (non): rovescia

```php
if ($oro >= 50 && $livello >= 3) { ... }
```

# Esempio
```php
<?php
$pioggia = false;
$ombrello = true;
var_dump(!$pioggia || $ombrello);
```

# Esercizio
Completa `puoEntrare($eta, $biglietto)`: vero se l'età è almeno 12 **e** c'è il biglietto, oppure se l'età è almeno 65.

# Codice
```php
<?php
function puoEntrare($eta, $biglietto) {
    // scrivi qui
}
```

# Test
```php
eq("ragazzo con biglietto", puoEntrare(14, true), true);
eq("ragazzo senza", puoEntrare(14, false), false);
eq("bambino", puoEntrare(8, true), false);
eq("anziano", puoEntrare(70, false), true);
```

# Suggerimenti
1. Due casi uniti da `||`.
2. `return ($eta >= 12 && $biglietto) || $eta >= 65;`

# Soluzione
```php
<?php
function puoEntrare($eta, $biglietto) {
    return ($eta >= 12 && $biglietto) || $eta >= 65;
}
```
