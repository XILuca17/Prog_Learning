---
title: "Eccezioni personalizzate"
type: code
xp: 25
---

# Spiegazione
Puoi creare i tuoi tipi di eccezione estendendo `Exception`, e catturarli separatamente:

```php
class PozioneFinita extends Exception {}

try {
    throw new PozioneFinita("borsa vuota");
} catch (PozioneFinita $e) {
    echo "compra pozioni!";
}
```

# Esempio
```php
<?php
class TroppoCaldo extends Exception {}
try {
    throw new TroppoCaldo("40 gradi");
} catch (TroppoCaldo $e) {
    echo "errore: " . $e->getMessage() . "\n";
}
```

# Esercizio
Crea l'eccezione `ManaInsufficiente` e la funzione `lancia(int $mana, int $costo): int` che restituisce il mana rimasto o lancia `ManaInsufficiente`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("lancio", lancia(20, 5), 15);
$preso = false;
try {
    lancia(3, 10);
} catch (ManaInsufficiente $e) {
    $preso = true;
}
check("eccezione giusta", $preso, "deve lanciare ManaInsufficiente");
check("è un'Exception", is_subclass_of("ManaInsufficiente", "Exception"));
```

# Suggerimenti
1. `class ManaInsufficiente extends Exception {}`
2. `throw new ManaInsufficiente(...)`

# Soluzione
```php
<?php
class ManaInsufficiente extends Exception {}

function lancia(int $mana, int $costo): int {
    if ($costo > $mana) {
        throw new ManaInsufficiente("mana insufficiente");
    }
    return $mana - $costo;
}
```
