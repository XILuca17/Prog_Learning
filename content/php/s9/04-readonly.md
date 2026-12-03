---
title: "Proprietà immutabili: readonly"
type: code
xp: 25
---

# Spiegazione
Una proprietà `readonly` si assegna **una sola volta** (di solito nel costruttore) e poi non cambia più: tentare di modificarla dà errore.

```php
class Coordinate {
    public function __construct(
        public readonly float $lat,
        public readonly float $lon,
    ) {}
}
```

Per "cambiarla" si crea un **nuovo** oggetto.

# Esempio
```php
<?php
class Id {
    public function __construct(public readonly int $valore) {}
}
$i = new Id(7);
echo $i->valore . "\n";
```

# Esercizio
Crea la classe `Prezzo` con `public readonly int $centesimi` e il metodo `conSconto(int $percentuale): Prezzo` che restituisce un **nuovo** Prezzo scontato (arrotondato con `intdiv`).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
$p = new Prezzo(1000);
$s = $p->conSconto(25);
eq("scontato", $s->centesimi, 750);
eq("originale", $p->centesimi, 1000);
check("readonly", (new ReflectionProperty("Prezzo", "centesimi"))->isReadOnly(), "centesimi deve essere readonly");
```

# Suggerimenti
1. `public readonly int $centesimi` nel costruttore.
2. Restituisci `new Prezzo(...)`.

# Soluzione
```php
<?php
class Prezzo {
    public function __construct(public readonly int $centesimi) {}

    public function conSconto(int $percentuale): Prezzo {
        return new Prezzo(intdiv($this->centesimi * (100 - $percentuale), 100));
    }
}
```
