---
title: "Sempre e comunque: finally"
type: code
xp: 25
---

# Spiegazione
`finally` si esegue **sempre**, che ci sia un errore o no:

```php
try {
    rischioso();
} catch (Exception $e) {
    echo "errore";
} finally {
    echo "fine";
}
```

# Esempio
```php
<?php
try {
    echo "provo\n";
} finally {
    echo "fine\n";
}
```

# Esercizio
Definisci `prova(callable $f, array &$registro): mixed`: esegue `$f()`; aggiunge a `$registro` `"ok"` o `"errore"` (se lancia una `Exception`) e **sempre** `"fine"`. Restituisce il risultato o `null`. (`&` vuol dire che l'array passato viene modificato.)

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
$reg = [];
eq("valido", prova(fn() => 5, $reg), 5);
eq("registro ok", $reg, ["ok", "fine"]);
$reg2 = [];
eq("errore", prova(function () { throw new Exception("x"); }, $reg2), null);
eq("registro errore", $reg2, ["errore", "fine"]);
```

# Suggerimenti
1. "ok" dopo `$f()` nel `try`, "errore" nel `catch`.
2. "fine" nel `finally`.

# Soluzione
```php
<?php
function prova(callable $f, array &$registro): mixed {
    $r = null;
    try {
        $r = $f();
        $registro[] = "ok";
    } catch (Exception $e) {
        $registro[] = "errore";
    } finally {
        $registro[] = "fine";
    }
    return $r;
}
```
