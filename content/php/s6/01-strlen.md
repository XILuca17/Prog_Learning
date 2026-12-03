---
title: "Lunghezza e maiuscole"
type: code
xp: 25
---

# Spiegazione
Funzioni base sulle stringhe:

```php
strlen("pixel");        // 5
strtoupper("ciao");     // CIAO
strtolower("CIAO");     // ciao
ucfirst("ada");         // Ada
trim("  ciao  ");       // "ciao"
```

Per testi con lettere accentate esistono le versioni `mb_` (`mb_strlen`, `mb_strtoupper`).

# Esempio
```php
<?php
echo strtoupper(trim("  drago ")) . " " . strlen("drago") . "\n";
```

# Esercizio
Definisci `pulisci(string $nome): string`: toglie gli spazi ai lati, mette tutto in minuscolo e poi la prima lettera maiuscola (`"  aDA "` → `"Ada"`).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("aDA", pulisci("  aDA "), "Ada");
eq("bob", pulisci("bob"), "Bob");
```

# Suggerimenti
1. Applica le funzioni una dentro l'altra.
2. `ucfirst(strtolower(trim($nome)))`

# Soluzione
```php
<?php
function pulisci(string $nome): string {
    return ucfirst(strtolower(trim($nome)));
}
```
