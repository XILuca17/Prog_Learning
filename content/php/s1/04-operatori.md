---
title: "Divisione intera e resto"
type: code
xp: 25
---

# Spiegazione
Oltre a `+ - * /`:

| | |
|---|---|
| `%` | resto: `17 % 5` → `2` |
| `intdiv(a, b)` | divisione intera: `intdiv(17, 5)` → `3` |
| `**` | potenza: `2 ** 3` → `8` |

# Esempio
```php
<?php
echo intdiv(17, 5) . " " . 17 % 5 . "\n";
```

# Esercizio
`$totale = 100` minuti: calcola le ore piene in `$ore` e i minuti avanzati in `$minuti`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("ore", $ore, 1);
eq("minuti", $minuti, 40);
```

# Suggerimenti
1. Un'ora ha 60 minuti.
2. `intdiv($totale, 60)` e `$totale % 60`.

# Soluzione
```php
<?php
$totale = 100;
$ore = intdiv($totale, 60);
$minuti = $totale % 60;
```
