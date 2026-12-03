---
title: "Valori che possono mancare: ?tipo"
type: code
xp: 25
---

# Spiegazione
Un `?` davanti al tipo vuol dire "questo tipo **oppure null**":

```php
function trova(array $lista, string $nome): ?int {
    $i = array_search($nome, $lista);
    return $i === false ? null : $i;
}
```

# Esempio
```php
<?php
function iniziale(?string $nome): string {
    return $nome === null ? "?" : $nome[0];
}
echo iniziale("Ada") . iniziale(null) . "\n";
```

# Esercizio
Definisci `primoPari(array $numeri): ?int`: il primo numero pari, oppure `null`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("trovato", primoPari([3, 8, 10]), 8);
eq("nessuno", primoPari([1, 3]), null);
check("tipo ?int", (string) (new ReflectionFunction("primoPari"))->getReturnType() === "?int", "il tipo di ritorno deve essere ?int");
```

# Suggerimenti
1. Il tipo di ritorno è `?int`.
2. Dopo il ciclo `return null;`.

# Soluzione
```php
<?php
function primoPari(array $numeri): ?int {
    foreach ($numeri as $n) {
        if ($n % 2 === 0) {
            return $n;
        }
    }
    return null;
}
```
