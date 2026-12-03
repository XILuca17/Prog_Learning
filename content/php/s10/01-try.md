---
title: "Gestire gli errori: try/catch"
type: code
xp: 25
---

# Spiegazione
Se un'operazione può fallire, mettila in un `try`: l'errore (eccezione) viene "catturato" dal `catch` invece di fermare il programma.

```php
try {
    $r = intdiv(10, 0);
} catch (DivisionByZeroError $e) {
    echo "Errore: " . $e->getMessage();
}
```

# Esempio
```php
<?php
try {
    echo intdiv(1, 0);
} catch (DivisionByZeroError $e) {
    echo "impossibile\n";
}
```

# Esercizio
Definisci `dividi(int $a, int $b): ?int`: restituisce `intdiv($a, $b)`, oppure `null` se `$b` è zero (cattura `DivisionByZeroError`).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("ok", dividi(17, 5), 3);
eq("zero", dividi(1, 0), null);
```

# Suggerimenti
1. Metti il `return intdiv(...)` nel `try`.
2. Nel `catch (DivisionByZeroError $e)` restituisci `null`.

# Soluzione
```php
<?php
function dividi(int $a, int $b): ?int {
    try {
        return intdiv($a, $b);
    } catch (DivisionByZeroError $e) {
        return null;
    }
}
```
