---
title: "foreach con chiave e valore"
type: code
xp: 25
---

# Spiegazione
Con `as $chiave => $valore` ottieni anche la chiave (utile con gli array associativi):

```php
$voti = ["Ada" => 9, "Bob" => 6];
foreach ($voti as $nome => $voto) {
    echo "$nome: $voto\n";
}
```

# Esempio
```php
<?php
$p = ["mela" => 1, "pera" => 2];
foreach ($p as $frutto => $prezzo) {
    echo "$frutto costa $prezzo\n";
}
```

# Esercizio
Completa `promossi($voti)`: la lista dei nomi con voto **almeno 6**, nell'ordine dell'array.

# Codice
```php
<?php
function promossi($voti) {
    // scrivi qui
}
```

# Test
```php
eq("promossi", promossi(["Zoe" => 7, "Bob" => 5, "Ada" => 6]), ["Zoe", "Ada"]);
```

# Suggerimenti
1. `foreach ($voti as $nome => $voto)`
2. Aggiungi con `$r[] = $nome;`.

# Soluzione
```php
<?php
function promossi($voti) {
    $r = [];
    foreach ($voti as $nome => $voto) {
        if ($voto >= 6) {
            $r[] = $nome;
        }
    }
    return $r;
}
```
