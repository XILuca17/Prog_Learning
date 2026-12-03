---
title: "Interfacce"
type: code
xp: 25
---

# Spiegazione
Un'**interfaccia** elenca i metodi che una classe **deve** avere. Una classe la rispetta con `implements`; classi diverse con la stessa interfaccia si usano allo stesso modo.

```php
interface Forma {
    public function area(): float;
}
class Quadrato implements Forma {
    public function __construct(private float $lato) {}
    public function area(): float { return $this->lato ** 2; }
}
```

# Esempio
```php
<?php
interface Suono {
    public function verso(): string;
}
class Cane implements Suono {
    public function verso(): string { return "bau"; }
}
echo (new Cane())->verso() . "\n";
```

# Esercizio
Data l'interfaccia `Forma`, crea `Rettangolo(base, altezza)` e `Cerchio(raggio)` che la implementano, e la funzione `areaTotale(array $forme): float`.

# Codice
```php
<?php
interface Forma {
    public function area(): float;
}

// scrivi qui
```

# Test
```php
eq("rettangolo", (new Rettangolo(2, 3))->area(), 6);
eq("totale", areaTotale([new Rettangolo(1, 1), new Cerchio(1)]), 1 + M_PI);
check("implementa", new Cerchio(1) instanceof Forma, "Cerchio deve implementare Forma");
```

# Suggerimenti
1. `class Rettangolo implements Forma`
2. Pi greco è `M_PI`.

# Soluzione
```php
<?php
interface Forma {
    public function area(): float;
}

class Rettangolo implements Forma {
    public function __construct(private float $base, private float $altezza) {}

    public function area(): float {
        return $this->base * $this->altezza;
    }
}

class Cerchio implements Forma {
    public function __construct(private float $raggio) {}

    public function area(): float {
        return M_PI * $this->raggio ** 2;
    }
}

function areaTotale(array $forme): float {
    return array_sum(array_map(fn(Forma $f) => $f->area(), $forme));
}
```
