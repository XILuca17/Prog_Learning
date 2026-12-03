---
title: "Scorciatoie: ? : e ??"
type: code
xp: 25
---

# Spiegazione
- `cond ? a : b`: sceglie tra due valori
- `$x ?? "riserva"`: usa `$x` se esiste e non è `null`, altrimenti la riserva

```php
$stato = $vite > 0 ? "vivo" : "sconfitto";
$nome = $utente ?? "ospite";
```

# Esempio
```php
<?php
$n = 7;
echo ($n % 2 === 0 ? "pari" : "dispari") . "\n";
$titolo = null;
echo ($titolo ?? "senza titolo") . "\n";
```

# Esercizio
Completa `saluto($nome)`: se `$nome` è `null` usa `"viaggiatore"` (con `??`) e restituisci `"Ciao, NOME!"`.

# Codice
```php
<?php
function saluto($nome) {
    // scrivi qui
}
```

# Test
```php
eq("con nome", saluto("Ada"), "Ciao, Ada!");
eq("senza", saluto(null), "Ciao, viaggiatore!");
```

# Suggerimenti
1. `$n = $nome ?? "viaggiatore";`
2. Poi restituisci la frase con l'interpolazione.

# Soluzione
```php
<?php
function saluto($nome) {
    $n = $nome ?? "viaggiatore";
    return "Ciao, {$n}!";
}
```
