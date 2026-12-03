---
title: "Aggiungere e togliere"
type: code
xp: 25
---

# Spiegazione
- `$a[] = x;` aggiunge in fondo
- `array_pop($a)` toglie e restituisce l'ultimo
- `array_shift($a)` toglie e restituisce il primo
- `array_unshift($a, x)` aggiunge all'inizio

# Esempio
```php
<?php
$p = [1, 2];
$p[] = 3;
echo array_pop($p) . " " . count($p) . "\n";
```

# Esercizio
Completa `turno($coda, $nuovo)`: aggiunge `$nuovo` in fondo, toglie il **primo** elemento e restituisce un array `[uscito, codaAggiornata]`.

# Codice
```php
<?php
function turno($coda, $nuovo) {
    // scrivi qui
}
```

# Test
```php
eq("turno", turno(["Ada", "Bob"], "Cid"), ["Ada", ["Bob", "Cid"]]);
```

# Suggerimenti
1. `$coda[] = $nuovo;`
2. `$uscito = array_shift($coda);`

# Soluzione
```php
<?php
function turno($coda, $nuovo) {
    $coda[] = $nuovo;
    $uscito = array_shift($coda);
    return [$uscito, $coda];
}
```
