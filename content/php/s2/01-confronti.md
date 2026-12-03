---
title: "Vero o falso"
type: code
xp: 25
---

# Spiegazione
I confronti danno `true` o `false`:

| | |
|---|---|
| `===` uguale (anche nel tipo) | `!==` diverso |
| `<` `>` `<=` `>=` | minore, maggiore… |

Usa `===`: `5 == "5"` è vero, ma `5 === "5"` è falso, ed è quasi sempre quello che vuoi.

# Esempio
```php
<?php
var_dump(5 > 3, 5 === "5");
```

# Esercizio
Con `$vite = 0`, crea `$sconfitto` che vale `true` se le vite sono uguali a 0 (usa un confronto).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("sconfitto", $sconfitto, true);
```

# Suggerimenti
1. `$sconfitto = $vite === 0;`
2. Tre uguali.

# Soluzione
```php
<?php
$vite = 0;
$sconfitto = $vite === 0;
```
