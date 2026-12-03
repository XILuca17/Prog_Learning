---
title: "Cercare negli array"
type: code
xp: 25
---

# Spiegazione
- `in_array($x, $a)`: `true` se il valore c'è
- `array_key_exists($k, $a)` o `isset($a[$k])`: la chiave c'è?
- `array_search($x, $a)`: la chiave del valore (o `false`)

```php
$prezzi = ["spada" => 50];
$p = $prezzi["arco"] ?? -1;    // -1 se manca
```

# Esempio
```php
<?php
$z = ["corda", "torcia"];
var_dump(in_array("torcia", $z));
```

# Esercizio
Completa `prezzo($listino, $oggetto)`: il prezzo, oppure `-1` se l'oggetto non è nel listino.

# Codice
```php
<?php
function prezzo($listino, $oggetto) {
    // scrivi qui
}
```

# Test
```php
eq("presente", prezzo(["spada" => 50], "spada"), 50);
eq("assente", prezzo(["spada" => 50], "arco"), -1);
```

# Suggerimenti
1. `??` evita l'errore sulla chiave mancante.
2. `return $listino[$oggetto] ?? -1;`

# Soluzione
```php
<?php
function prezzo($listino, $oggetto) {
    return $listino[$oggetto] ?? -1;
}
```
