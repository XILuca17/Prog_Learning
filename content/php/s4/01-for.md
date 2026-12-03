---
title: "Ripetere N volte: for"
type: code
xp: 25
---

# Spiegazione
Il `for` ha tre parti: inizio, condizione, passo:

```php
for ($i = 0; $i < 3; $i++) {
    echo "giro $i\n";
}
```

# Esempio
```php
<?php
for ($i = 1; $i <= 3; $i++) {
    echo str_repeat("*", $i) . "\n";
}
```

# Esercizio
Stampa i numeri da 0 a 4, uno per riga, con un `for`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("da 0 a 4", explode("\n", trim($OUTPUT)), ["0", "1", "2", "3", "4"]);
```

# Suggerimenti
1. `for ($i = 0; $i < 5; $i++)`
2. Nel blocco `echo $i . "\n";`.

# Soluzione
```php
<?php
for ($i = 0; $i < 5; $i++) {
    echo $i . "\n";
}
```
