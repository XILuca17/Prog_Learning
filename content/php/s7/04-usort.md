---
title: "Ordinare a modo tuo: usort"
type: code
xp: 25
---

# Spiegazione
`usort($a, funzione)` ordina con una funzione di **confronto** che restituisce un numero negativo, zero o positivo. L'operatore **astronave** `<=>` fa proprio questo:

```php
usort($eroi, fn($a, $b) => $b["punti"] <=> $a["punti"]);   // per punti, decrescente
```

# Esempio
```php
<?php
$p = ["kiwi", "banana", "fico"];
usort($p, fn($a, $b) => strlen($a) <=> strlen($b));
echo implode(" ", $p) . "\n";
```

# Esercizio
Definisci `classifica(array $giocatori): array`: riceve array `["nome" => ..., "punti" => ...]` e li ordina per punti **decrescenti** e, a parità, per nome.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
$c = classifica([["nome" => "Bob", "punti" => 5], ["nome" => "Cid", "punti" => 9], ["nome" => "Ada", "punti" => 9]]);
eq("ordine", array_column($c, "nome"), ["Ada", "Cid", "Bob"]);
```

# Suggerimenti
1. L'astronave confronta anche array, elemento per elemento.
2. `[$b["punti"], $a["nome"]] <=> [$a["punti"], $b["nome"]]`

# Soluzione
```php
<?php
function classifica(array $giocatori): array {
    usort($giocatori, fn($a, $b) => [$b["punti"], $a["nome"]] <=> [$a["punti"], $b["nome"]]);
    return $giocatori;
}
```
