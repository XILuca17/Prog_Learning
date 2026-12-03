---
title: "Proprietà e metodi statici"
type: code
xp: 25
---

# Spiegazione
`static` appartiene alla **classe**, non ai singoli oggetti. Si usa con `NomeClasse::` (o `self::` dentro la classe).

```php
class Dado {
    public static int $lanci = 0;
    public static function facce(): int { return 6; }
}
echo Dado::facce();
```

# Esempio
```php
<?php
class Contatore {
    public static int $totale = 0;
    public function __construct() {
        self::$totale++;
    }
}
new Contatore();
new Contatore();
echo Contatore::$totale . "\n";
```

# Esercizio
Crea la classe `Moneta` con costruttore promosso `(public float $valore)` e il metodo statico `daCentesimi(int $c): Moneta` che crea una moneta con valore `$c / 100`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
$m = Moneta::daCentesimi(250);
check("è una Moneta", $m instanceof Moneta);
eq("valore", $m->valore, 2.5);
```

# Suggerimenti
1. `public static function daCentesimi(int $c): Moneta`
2. `return new Moneta($c / 100);`

# Soluzione
```php
<?php
class Moneta {
    public function __construct(public float $valore) {}

    public static function daCentesimi(int $c): Moneta {
        return new Moneta($c / 100);
    }
}
```
