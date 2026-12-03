---
title: "Boss: il negozio di pozioni"
type: boss
xp: 120
---

# Spiegazione
Il primo boss controlla i conti. Scrivi tutto nello stesso editor, una fase dopo l'altra.

# Esempio
```php
<?php
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```php
<?php
// scrivi qui
```

# Fase 1
Crea `$prezzo = 12` e `$quantita = 5`, poi `$totale` con il loro prodotto.

# Test 1
```php
eq("totale", $totale, 60);
```

# Suggerimenti 1
1. `$totale = $prezzo * $quantita;`
2. Le variabili hanno il `$`.

# Fase 2
Il cliente paga `$pagato = 100`. Calcola `$resto`, le monete da 20 (`$monete20`, divisione intera) e l'`$avanzo`.

# Test 2
```php
eq("resto", $resto, 40);
eq("monete da 20", $monete20, 2);
eq("avanzo", $avanzo, 0);
```

# Suggerimenti 2
1. `intdiv($resto, 20)`
2. `$resto % 20`

# Fase 3
Stampa `5 pozioni x 12 = 60, resto 40` usando l'interpolazione.

# Test 3
```php
check("scontrino", str_contains($OUTPUT, "5 pozioni x 12 = 60, resto 40"), "atteso: 5 pozioni x 12 = 60, resto 40");
```

# Suggerimenti 3
1. Virgolette doppie con `{$quantita}` ecc.
2. Non dimenticare `\n`.

# Suggerimenti
1. `$totale = $prezzo * $quantita;`
2. Le variabili hanno il `$`.

# Soluzione
```php
<?php
$prezzo = 12;
$quantita = 5;
$totale = $prezzo * $quantita;
$pagato = 100;
$resto = $pagato - $totale;
$monete20 = intdiv($resto, 20);
$avanzo = $resto % 20;
echo "{$quantita} pozioni x {$prezzo} = {$totale}, resto {$resto}\n";
```
