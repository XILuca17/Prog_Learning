---
title: "Virgolette doppie e singole"
type: predict
xp: 20
---

# Spiegazione
Ricorda: il punto unisce, le doppie virgolette interpolano, le singole no. E `"5" + 1` in PHP fa 6 (la stringa diventa numero), mentre `"5" . 1` fa `51`.

# Esempio
```php
<?php
$x = 2;
echo "x vale $x\n";
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```php
<?php
$a = 5;
$b = "5";
echo $a + 1, "\n";
echo $b . 1, "\n";
echo "a = $a\n";
echo 'a = $a', "\n";
```

# Suggerimenti
1. `echo` accetta più valori separati da virgole.
2. Con le virgolette singole `$a` non viene sostituita.

# Soluzione
```
6
51
a = 5
a = $a
```
