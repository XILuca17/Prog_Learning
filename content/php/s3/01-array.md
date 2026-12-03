---
title: "Creare un array"
type: code
xp: 25
---

# Spiegazione
Un **array** contiene più valori, tra parentesi quadre. Le posizioni partono da 0:

```php
$zaino = ["spada", "pozione", "mappa"];
echo $zaino[0];         // spada
echo count($zaino);     // 3
```

# Esempio
```php
<?php
$n = [4, 8, 15];
echo $n[1] . " " . count($n) . "\n";
```

# Esercizio
Crea l'array `$pianeti` con `"Mercurio"`, `"Venere"`, `"Terra"` e la variabile `$ultimo` con l'ultimo elemento (usa `count`, non scrivere il nome).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("pianeti", $pianeti, ["Mercurio", "Venere", "Terra"]);
eq("ultimo", $ultimo, "Terra");
check("con count", str_contains(file_get_contents(__DIR__ . "/main.php"), "count"), "usa count per trovare l'ultimo");
```

# Suggerimenti
1. L'ultimo indice è `count($pianeti) - 1`.
2. `$ultimo = $pianeti[count($pianeti) - 1];`

# Soluzione
```php
<?php
$pianeti = ["Mercurio", "Venere", "Terra"];
$ultimo = $pianeti[count($pianeti) - 1];
```
