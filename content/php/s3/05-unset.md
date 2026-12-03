---
title: "Togliere per chiave: unset"
type: code
xp: 25
---

# Spiegazione
`unset($a[$chiave])` toglie un elemento da un array (associativo o no). Attenzione: negli array a indici numerici restano dei "buchi", e `array_values` rinumera da 0.

```php
$zaino = ["spada" => 1, "sasso" => 3];
unset($zaino["sasso"]);
```

# Esempio
```php
<?php
$v = ["a" => 1, "b" => 2];
unset($v["a"]);
echo count($v) . "\n";
```

# Esercizio
Completa `buttaVia($zaino, $oggetto)`: toglie la chiave `$oggetto` dall'array associativo e lo restituisce (se la chiave non c'è, lo restituisce invariato).

# Codice
```php
<?php
function buttaVia($zaino, $oggetto) {
    // scrivi qui
}
```

# Test
```php
eq("buttato", buttaVia(["spada" => 1, "sasso" => 3], "sasso"), ["spada" => 1]);
eq("assente", buttaVia(["spada" => 1], "arco"), ["spada" => 1]);
```

# Suggerimenti
1. `unset($zaino[$oggetto]);`
2. Poi `return $zaino;` (unset su una chiave mancante non dà errore).

# Soluzione
```php
<?php
function buttaVia($zaino, $oggetto) {
    unset($zaino[$oggetto]);
    return $zaino;
}
```
