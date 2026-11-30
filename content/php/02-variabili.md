---
title: Tipi e operatori
type: predict
xp: 20
---

# Spiegazione
PHP converte i tipi in automatico, a volte in modo sorprendente:

- `+` è **solo** per i numeri: `"5" + 3` dà `8`
- `.` è **solo** per le stringhe: `5 . 3` dà `"53"`
- `intdiv(7, 2)` è la divisione intera (3), `%` il resto
- `**` è la potenza: `2 ** 3` = 8

Gli operatori combinati: `$x += 2`, `$x .= "!"`, `$x++`.

# Esempio
```php
<?php
$a = "10";
echo $a + 5, "\n";    // 15
echo $a . 5, "\n";    // 105
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```php
<?php
$x = 3;
$y = "4";
echo $x + $y, "\n";
echo $x . $y, "\n";
$x **= 2;
$y .= "!";
echo "$x $y\n";
echo intdiv($x, 2) + $x % 2, "\n";
```

# Suggerimenti
1. Prima riga: somma tra numeri (la stringa "4" diventa 4). Seconda: unione di testi.
2. `$x **= 2` eleva al quadrato: 3² = 9. `$y .= "!"` attacca un punto esclamativo.
3. intdiv(9, 2) fa 4 e 9 % 2 fa 1.

# Soluzione
```
7
34
9 4!
5
```
