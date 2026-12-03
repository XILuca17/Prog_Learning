---
title: "Boss: il quartiermastro"
type: boss
xp: 120
---

# Spiegazione
Il quartiermastro gestisce l'inventario della nave.

# Esempio
```php
<?php
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```php
<?php
// scrivi qui
```

# Fase 1
Scrivi `nomiCostosi(array $oggetti, int $soglia): array`: i nomi degli oggetti (`["nome", "prezzo"]`) con prezzo almeno uguale alla soglia, in ordine alfabetico.

# Test 1
```php
eq("costosi", nomiCostosi([["nome" => "spada", "prezzo" => 50], ["nome" => "arco", "prezzo" => 70], ["nome" => "mela", "prezzo" => 1]], 50), ["arco", "spada"]);
```

# Suggerimenti 1
1. `array_filter` poi `array_column(..., "nome")`.
2. Infine `sort`.

# Fase 2
Scrivi `perPrezzo(array $oggetti): array`: gli oggetti ordinati per prezzo crescente.

# Test 2
```php
eq("ordine", array_column(perPrezzo([["nome" => "b", "prezzo" => 9], ["nome" => "a", "prezzo" => 2]]), "nome"), ["a", "b"]);
```

# Suggerimenti 2
1. `usort` con `<=>`.
2. Restituisci l'array ordinato.

# Fase 3
Scrivi `valoreTotale(array $oggetti): int` con `array_sum` e `array_column`.

# Test 3
```php
eq("totale", valoreTotale([["nome" => "a", "prezzo" => 5], ["nome" => "b", "prezzo" => 7]]), 12);
eq("vuoto", valoreTotale([]), 0);
```

# Suggerimenti 3
1. `array_column($oggetti, "prezzo")`
2. Poi `array_sum`.

# Suggerimenti
1. `array_filter` poi `array_column(..., "nome")`.
2. Infine `sort`.

# Soluzione
```php
<?php
function nomiCostosi(array $oggetti, int $soglia): array {
    $nomi = array_column(array_filter($oggetti, fn($o) => $o["prezzo"] >= $soglia), "nome");
    sort($nomi);
    return $nomi;
}

function perPrezzo(array $oggetti): array {
    usort($oggetti, fn($a, $b) => $a["prezzo"] <=> $b["prezzo"]);
    return $oggetti;
}

function valoreTotale(array $oggetti): int {
    return array_sum(array_column($oggetti, "prezzo"));
}
```
