---
title: "Lanciare un errore: throw"
type: code
xp: 25
---

# Spiegazione
Anche tu puoi **lanciare** un'eccezione quando i dati non vanno bene:

```php
function impostaEta(int $eta): int {
    if ($eta < 0) {
        throw new InvalidArgumentException("età negativa");
    }
    return $eta;
}
```

# Esempio
```php
<?php
try {
    throw new Exception("qualcosa non va");
} catch (Exception $e) {
    echo $e->getMessage() . "\n";
}
```

# Esercizio
Definisci `preleva(int $saldo, int $importo): int`: il nuovo saldo, oppure lancia `InvalidArgumentException` con messaggio `"saldo insufficiente"` se l'importo è troppo alto.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("prelievo", preleva(100, 30), 70);
$msg = null;
try {
    preleva(10, 50);
} catch (InvalidArgumentException $e) {
    $msg = $e->getMessage();
}
eq("eccezione", $msg, "saldo insufficiente");
```

# Suggerimenti
1. `throw new InvalidArgumentException("saldo insufficiente");`
2. Altrimenti restituisci la differenza.

# Soluzione
```php
<?php
function preleva(int $saldo, int $importo): int {
    if ($importo > $saldo) {
        throw new InvalidArgumentException("saldo insufficiente");
    }
    return $saldo - $importo;
}
```
