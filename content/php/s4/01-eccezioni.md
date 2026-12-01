---
title: Eccezioni
type: predict
xp: 30
---

# Spiegazione
In PHP gli errori gravi sono **eccezioni** che si lanciano con `throw` e si gestiscono con `try/catch/finally`:

```php
<?php
function dividi(int $a, int $b): float {
    if ($b === 0) {
        throw new InvalidArgumentException("divisione per zero");
    }
    return $a / $b;
}

try {
    echo dividi(1, 0);
} catch (InvalidArgumentException $e) {
    echo "Errore: " . $e->getMessage();
} finally {
    echo " (fine)";
}
```

- si possono catturare più tipi: `catch (TypeError | ValueError $e)`
- `Exception` è la base delle eccezioni "normali"; `Error` di quelle interne gravi; entrambe implementano `Throwable`
- le tue eccezioni: `class SaldoInsufficiente extends Exception {}`

# Esempio
```php
<?php
try {
    intdiv(1, 0);
} catch (DivisionByZeroError $e) {
    echo get_class($e);   // DivisionByZeroError
}
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```php
<?php
class Troppo extends Exception {}

function controlla(int $n): string {
    try {
        if ($n > 10) throw new Troppo("troppo grande: $n");
        if ($n < 0) throw new InvalidArgumentException("negativo");
        return "ok $n";
    } catch (Troppo $e) {
        return "catturato: " . $e->getMessage();
    } finally {
        echo "[controllo $n] ";
    }
}

echo controlla(5), "\n";
echo controlla(42), "\n";
try {
    echo controlla(-1), "\n";
} catch (Exception $e) {
    echo get_class($e), "\n";
}
```

# Suggerimenti
1. Il `finally` stampa sempre, **prima** che il valore restituito venga stampato dall'`echo` esterno.
2. `Troppo` viene catturata dentro la funzione; `InvalidArgumentException` no, quindi esce dalla funzione.
3. Nel terzo caso il `finally` stampa comunque, poi l'eccezione arriva al `catch` esterno.

# Soluzione
```
[controllo 5] ok 5
[controllo 42] catturato: troppo grande: 42
[controllo -1] InvalidArgumentException
```
