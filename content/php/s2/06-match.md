---
title: "Scegliere un valore: match"
type: code
xp: 25
---

# Spiegazione
`match` confronta un valore con vari casi (con `===`) e **restituisce** il risultato del caso giusto. `default` copre tutto il resto.

```php
$nome = match ($giorno) {
    1 => "lunedì",
    2 => "martedì",
    6, 7 => "weekend",
    default => "altro",
};
```

# Esempio
```php
<?php
$c = "r";
echo match ($c) {
    "r" => "rosso",
    "v" => "verde",
    default => "?",
} . "\n";
```

# Esercizio
Completa `valore($rarita)` con `match`: `"comune"` → 1, `"raro"` → 5, `"epico"` e `"leggendario"` → 20, qualsiasi altra cosa → 0.

# Codice
```php
<?php
function valore($rarita) {
    // scrivi qui
}
```

# Test
```php
eq("comune", valore("comune"), 1);
eq("raro", valore("raro"), 5);
eq("epico", valore("epico"), 20);
eq("leggendario", valore("leggendario"), 20);
eq("altro", valore("boh"), 0);
```

# Suggerimenti
1. Due valori nello stesso caso si separano con la virgola.
2. Non dimenticare `default` e il `;` finale.

# Soluzione
```php
<?php
function valore($rarita) {
    return match ($rarita) {
        "comune" => 1,
        "raro" => 5,
        "epico", "leggendario" => 20,
        default => 0,
    };
}
```
