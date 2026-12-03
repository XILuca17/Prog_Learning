---
title: "Spezzare e unire: explode e implode"
type: code
xp: 25
---

# Spiegazione
- `explode(" ", $testo)` spezza la stringa in un **array**
- `implode("-", $array)` fa il contrario

```php
explode(",", "a,b,c");       // ["a", "b", "c"]
implode(" | ", ["x", "y"]);  // "x | y"
```

# Esempio
```php
<?php
$p = explode(" ", "il gatto nero");
echo count($p) . " " . implode("_", $p) . "\n";
```

# Esercizio
Definisci `slug(string $titolo): string`: tutto minuscolo e le parole unite da trattini (`"Il Drago Rosso"` → `"il-drago-rosso"`).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("titolo", slug("Il Drago Rosso"), "il-drago-rosso");
eq("una parola", slug("Bit"), "bit");
```

# Suggerimenti
1. Prima `strtolower`, poi `explode(" ", ...)`.
2. Infine `implode("-", ...)`.

# Soluzione
```php
<?php
function slug(string $titolo): string {
    return implode("-", explode(" ", strtolower($titolo)));
}
```
