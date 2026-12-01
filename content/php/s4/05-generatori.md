---
title: Generatori
type: order
xp: 30
---

# Spiegazione
Un **generatore** è una funzione che usa `yield` per produrre valori uno alla volta, senza costruire tutto l'array in memoria. Perfetto per file enormi o sequenze infinite.

```php
<?php
function numeri(int $da, int $a): Generator {
    for ($i = $da; $i <= $a; $i++) {
        yield $i;
    }
}
foreach (numeri(1, 3) as $n) echo $n;   // 123
```

- `yield $chiave => $valore` produce coppie chiave-valore
- `yield from altroGeneratore()` delega a un altro generatore
- `iterator_to_array($gen, false)` trasforma un generatore in array

# Esempio
```php
<?php
function righe(string $testo): Generator {
    foreach (explode("\n", $testo) as $i => $r) yield $i + 1 => $r;
}
```

# Esercizio
Riordina le righe del generatore `pari($limite)`, che produce i numeri pari da 0 fino a `$limite` compreso, e della funzione `somma($gen)`.

# Codice
```php
<?php
function pari(int $limite): Generator {
    for ($i = 0; $i <= $limite; $i += 2) {
        yield $i;
    }
}
function somma(iterable $valori): int {
    $s = 0;
    foreach ($valori as $v) $s += $v;
    return $s;
}
```

# Test
```php
eq("pari fino a 8", iterator_to_array(pari(8), false), [0, 2, 4, 6, 8]);
eq("somma", somma(pari(10)), 30);
eq("è un generatore", pari(2) instanceof Generator, true);
```

# Suggerimenti
1. Prima il generatore completo (firma, ciclo con `yield`, chiusure), poi la funzione `somma`.
2. In `somma`: inizializza `$s`, scorri, restituisci.

# Soluzione
```php
<?php
function pari(int $limite): Generator {
    for ($i = 0; $i <= $limite; $i += 2) {
        yield $i;
    }
}
function somma(iterable $valori): int {
    $s = 0;
    foreach ($valori as $v) $s += $v;
    return $s;
}
```
