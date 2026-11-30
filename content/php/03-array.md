---
title: Array e foreach
type: fill
xp: 25
---

# Spiegazione
In PHP gli array possono essere **liste** o **mappe** (chiave → valore):

```php
<?php
$frutti = ["mela", "pera"];          // lista
$prezzi = ["mela" => 1, "pera" => 2]; // array associativo
$frutti[] = "kiwi";                   // aggiunge in fondo
echo count($frutti);                  // 3
```

Si scorrono con `foreach`:

```php
<?php
foreach ($prezzi as $frutto => $prezzo) {
    echo "$frutto costa $prezzo\n";
}
```

# Esempio
```php
<?php
$voti = [7, 9, 5];
$somma = 0;
foreach ($voti as $v) {
    $somma += $v;
}
echo $somma / count($voti);
```

# Esercizio
Completa la funzione `inventario($oggetti)` che riceve un array associativo `nome => quantità` e restituisce il **totale** dei pezzi.

# Codice
```php
<?php
function inventario($oggetti) {
    $totale = 0;
    ___ ($oggetti as $nome => ___) {
        $totale ___ $quantita;
    }
    return ___;
}

echo inventario(["frecce" => 20, "pozioni" => 3]);
```

# Test
```php
eq("frecce e pozioni", inventario(["frecce" => 20, "pozioni" => 3]), 23);
eq("vuoto", inventario([]), 0);
eq("un oggetto", inventario(["chiave" => 1]), 1);
```

# Suggerimenti
1. Il ciclo per scorrere un array è `foreach`.
2. Dopo `=>` va la variabile del valore: qui si chiama `$quantita`.
3. Per aggiungere al totale si usa `+=`, e alla fine si restituisce `$totale`.

# Soluzione
```php
<?php
function inventario($oggetti) {
    $totale = 0;
    foreach ($oggetti as $nome => $quantita) {
        $totale += $quantita;
    }
    return $totale;
}

echo inventario(["frecce" => 20, "pozioni" => 3]);
```
