---
title: "Cercare e sostituire"
type: code
xp: 25
---

# Spiegazione
- `str_contains($s, "ago")`, `str_starts_with`, `str_ends_with` → `true`/`false`
- `strpos($s, "ago")` → la posizione, o `false`
- `str_replace("a", "b", $s)` → sostituisce tutte le occorrenze
- `substr_count($s, "a")` → quante volte compare

# Esempio
```php
<?php
$f = "banana";
var_dump(str_contains($f, "nan"));
echo substr_count($f, "a") . " " . str_replace("a", "o", $f) . "\n";
```

# Esercizio
Definisci `censura(string $frase, string $parola): string`: sostituisce ogni occorrenza della parola con tanti `*` quante sono le sue lettere.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***");
eq("niente", censura("tutto ok", "bug"), "tutto ok");
```

# Suggerimenti
1. `str_repeat("*", strlen($parola))` crea gli asterischi.
2. `str_replace($parola, ..., $frase)`

# Soluzione
```php
<?php
function censura(string $frase, string $parola): string {
    return str_replace($parola, str_repeat("*", strlen($parola)), $frase);
}
```
