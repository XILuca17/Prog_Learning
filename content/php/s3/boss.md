---
title: "Boss: il magazzino"
type: boss
xp: 120
---

# Spiegazione
Il magazziniere vuole i conti in ordine.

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
Crea l'array associativo `$scorte` con `"mele" => 10`, `"pere" => 4`, `"kiwi" => 0`.

# Test 1
```php
eq("scorte", $scorte, ["mele" => 10, "pere" => 4, "kiwi" => 0]);
```

# Suggerimenti 1
1. Chiave `=>` valore.
2. Tre coppie separate da virgole.

# Fase 2
Scrivi `disponibile($scorte, $frutto)`: vero se il frutto esiste e la quantità è maggiore di 0.

# Test 2
```php
eq("mele", disponibile($scorte, "mele"), true);
eq("kiwi", disponibile($scorte, "kiwi"), false);
eq("banane", disponibile($scorte, "banane"), false);
```

# Suggerimenti 2
1. `($scorte[$frutto] ?? 0) > 0`
2. Restituisci il confronto.

# Fase 3
Scrivi `vendi($scorte, $frutto)`: se disponibile toglie 1 e restituisce le scorte aggiornate, altrimenti le restituisce invariate.

# Test 3
```php
eq("venduta", vendi($scorte, "pere")["pere"], 3);
eq("esaurito", vendi($scorte, "kiwi")["kiwi"], 0);
```

# Suggerimenti 3
1. Usa `disponibile`.
2. `$scorte[$frutto]--;` e poi `return $scorte;`.

# Suggerimenti
1. Chiave `=>` valore.
2. Tre coppie separate da virgole.

# Soluzione
```php
<?php
$scorte = ["mele" => 10, "pere" => 4, "kiwi" => 0];

function disponibile($scorte, $frutto) {
    return ($scorte[$frutto] ?? 0) > 0;
}

function vendi($scorte, $frutto) {
    if (disponibile($scorte, $frutto)) {
        $scorte[$frutto]--;
    }
    return $scorte;
}
```
