---
title: "Pezzi di stringa: substr"
type: code
xp: 25
---

# Spiegazione
`substr($s, inizio, lunghezza)` prende un pezzo; con un inizio negativo conta dalla fine:

```php
substr("programmare", 0, 3);   // "pro"
substr("programmare", 3);      // "grammare"
substr("programmare", -2);     // "re"
```

# Esempio
```php
<?php
echo substr("dragone", 0, 5) . "\n";
```

# Esercizio
Definisci `codice(string $nome): string`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("Leonardo", codice("Leonardo"), "Leodo");
eq("Pixel", codice("Pixel"), "Pixel");
```

# Suggerimenti
1. Le prime 3: `substr($nome, 0, 3)`.
2. Le ultime 2: `substr($nome, -2)`.

# Soluzione
```php
<?php
function codice(string $nome): string {
    return substr($nome, 0, 3) . substr($nome, -2);
}
```
