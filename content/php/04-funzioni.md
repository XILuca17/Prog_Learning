---
title: Funzioni e stringhe
type: bug
xp: 25
---

# Spiegazione
Le funzioni si dichiarano con `function`. Puoi indicare i **tipi** dei parametri e del risultato:

```php
<?php
function saluta(string $nome): string {
    return "Ciao " . $nome;
}
```

Funzioni utili per le stringhe:
- `strlen($s)` lunghezza
- `strtoupper($s)`, `strtolower($s)`
- `str_repeat($s, $n)` ripete
- `ucfirst($s)` prima lettera maiuscola
- `strrev($s)` rovescia

# Esempio
```php
<?php
function urla(string $s): string {
    return strtoupper($s) . "!";
}
echo urla("evviva");   // EVVIVA!
```

# Esercizio
La funzione `palindromo($parola)` deve dire se una parola si legge uguale al contrario (senza badare alle maiuscole): "Anna" → `true`, "Pixel" → `false`. Ci sono dei bug: correggili.

# Codice
```php
<?php
function palindromo(string $parola): bool {
    $p = strtolower($parola)
    return $p = strrev($parola);
}

var_dump(palindromo("Anna"));
```

# Test
```php
eq("Anna", palindromo("Anna"), true);
eq("radar", palindromo("radar"), true);
eq("Pixel", palindromo("Pixel"), false);
eq("Otto", palindromo("Otto"), true);
eq("ab", palindromo("ab"), false);
```

# Suggerimenti
1. Manca un punto e virgola: PHP te lo segnala come errore di sintassi.
2. `=` assegna, `===` confronta.
3. Devi rovesciare la parola **già convertita in minuscolo** (`$p`), non quella originale.

# Soluzione
```php
<?php
function palindromo(string $parola): bool {
    $p = strtolower($parola);
    return $p === strrev($p);
}

var_dump(palindromo("Anna"));
```
