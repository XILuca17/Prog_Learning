---
title: "Valori predefiniti"
type: code
xp: 25
---

# Spiegazione
Un parametro può avere un valore predefinito, usato se non viene passato:

```php
function saluta(string $nome, string $saluto = "Ciao"): string {
    return "$saluto $nome";
}
saluta("Ada");          // Ciao Ada
saluta("Ada", "Ehi");   // Ehi Ada
```

# Esempio
```php
<?php
function potenza(int $b, int $e = 2): int {
    return $b ** $e;
}
echo potenza(3) . " " . potenza(2, 5) . "\n";
```

# Esercizio
Definisci `prezzoFinale(float $prezzo, int $sconto = 0): float` (lo sconto è una percentuale).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("senza sconto", prezzoFinale(50), 50);
eq("20%", prezzoFinale(50, 20), 40);
```

# Suggerimenti
1. `int $sconto = 0`
2. `return $prezzo * (100 - $sconto) / 100;`

# Soluzione
```php
<?php
function prezzoFinale(float $prezzo, int $sconto = 0): float {
    return $prezzo * (100 - $sconto) / 100;
}
```
