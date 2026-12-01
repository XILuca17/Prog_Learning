---
title: Funzioni sugli array
type: code
xp: 30
---

# Spiegazione
Le funzioni sugli array più usate:

- `array_map(fn, $a)` trasforma ogni elemento
- `array_filter($a, fn)` tiene gli elementi per cui la funzione è vera (**mantiene le chiavi**: usa `array_values` per rinumerarle)
- `array_reduce($a, fn, iniziale)` combina tutto in un valore
- `usort($a, fn)` ordina con una funzione di confronto (l'operatore `<=>` restituisce -1, 0 o 1)
- `array_sum`, `array_keys`, `array_column`, `in_array`, `array_unique`, `array_slice`

Le **arrow function** `fn($x) => $x * 2` sono funzioni brevi che vedono le variabili esterne.

# Esempio
```php
<?php
$prezzi = [5, 12, 8];
$cari = array_values(array_filter($prezzi, fn($p) => $p > 6));   // [12, 8]
usort($cari, fn($a, $b) => $a <=> $b);                           // [8, 12]
```

# Esercizio
Ogni prodotto è un array `["nome" => ..., "prezzo" => ..., "categoria" => ...]`. Scrivi:

1. `nomiEconomici($prodotti, $max)` → i nomi dei prodotti con prezzo **≤ $max**, in ordine alfabetico
2. `totalePerCategoria($prodotti)` → array associativo categoria → somma dei prezzi

# Codice
```php
<?php
function nomiEconomici(array $prodotti, float $max): array {
    return [];
}

function totalePerCategoria(array $prodotti): array {
    return [];
}
```

# Test
```php
$p = [
    ["nome" => "Spada", "prezzo" => 30, "categoria" => "armi"],
    ["nome" => "Arco", "prezzo" => 25, "categoria" => "armi"],
    ["nome" => "Pozione", "prezzo" => 5, "categoria" => "magia"],
];
eq("economici", nomiEconomici($p, 25), ["Arco", "Pozione"]);
eq("nessuno", nomiEconomici($p, 1), []);
eq("per categoria", totalePerCategoria($p), ["armi" => 55, "magia" => 5]);
```

# Suggerimenti
1. Filtra con `array_filter`, estrai i nomi con `array_map` (o `array_column`), poi `sort($nomi)` e `array_values`.
2. Per i totali usa un `foreach` con `$t[$c] = ($t[$c] ?? 0) + $prezzo`.
3. `??` restituisce il valore di destra se la chiave non esiste.

# Soluzione
```php
<?php
function nomiEconomici(array $prodotti, float $max): array {
    $economici = array_filter($prodotti, fn($p) => $p["prezzo"] <= $max);
    $nomi = array_map(fn($p) => $p["nome"], $economici);
    sort($nomi);
    return array_values($nomi);
}

function totalePerCategoria(array $prodotti): array {
    $totali = [];
    foreach ($prodotti as $p) {
        $c = $p["categoria"];
        $totali[$c] = ($totali[$c] ?? 0) + $p["prezzo"];
    }
    return $totali;
}
```
