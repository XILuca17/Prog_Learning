---
title: "Funzioni utili: sum, keys, column, unique"
type: code
xp: 25
---

# Spiegazione
```php
array_sum([1, 2, 3]);                  // 6
array_keys(["a" => 1, "b" => 2]);      // ["a", "b"]
array_column($righe, "nome");          // la colonna "nome" di un array di array
array_unique([1, 1, 2]);               // [1, 2] (chiavi originali!)
max([3, 9, 1]);                        // 9
```

# Esempio
```php
<?php
$r = [["n" => "a", "v" => 1], ["n" => "b", "v" => 5]];
echo array_sum(array_column($r, "v")) . "\n";
```

# Esercizio
Definisci `totaleCarrello(array $carrello): float`: riceve righe `["prezzo" => ..., "quantita" => ...]` e restituisce la somma di prezzo × quantità.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("totale", totaleCarrello([["prezzo" => 2.5, "quantita" => 2], ["prezzo" => 10, "quantita" => 1]]), 15);
eq("vuoto", totaleCarrello([]), 0);
```

# Suggerimenti
1. Prima `array_map` per i subtotali.
2. Poi `array_sum`.

# Soluzione
```php
<?php
function totaleCarrello(array $carrello): float {
    return array_sum(array_map(fn($r) => $r["prezzo"] * $r["quantita"], $carrello));
}
```
