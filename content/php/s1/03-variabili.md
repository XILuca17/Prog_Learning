---
title: "Variabili"
type: code
xp: 25
---

# Spiegazione
Le variabili in PHP iniziano **sempre** con il dollaro `$`:

```php
$vite = 3;
$nome = "Pixel";
$vite = $vite - 1;   // ora 2
$vite += 5;          // ora 7
```

# Esempio
```php
<?php
$oro = 50;
$oro += 10;
echo $oro . "\n";
```

# Esercizio
Crea `$monete = 20`, poi **aggiungi 15** e infine **raddoppia**, aggiornando sempre la stessa variabile.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("monete finali", $monete, 70);
```

# Suggerimenti
1. `$monete += 15;` e poi `$monete *= 2;`
2. Alla fine deve valere 70.

# Soluzione
```php
<?php
$monete = 20;
$monete += 15;
$monete *= 2;
```
