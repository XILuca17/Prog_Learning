---
title: Costruttori moderni e readonly
type: code
xp: 30
---

# Spiegazione
In PHP 8 il costruttore può dichiarare e assegnare le proprietà in una riga (**constructor promotion**):

```php
<?php
class Punto {
    public function __construct(
        public readonly int $x = 0,
        public readonly int $y = 0,
    ) {}
}
$p = new Punto(3, 4);
echo $p->x;        // 3
// $p->x = 9;      // Errore: proprietà readonly
```

- `readonly` si può assegnare **una sola volta** (nel costruttore)
- per "modificare" un oggetto immutabile si crea una **copia** con i valori nuovi (spesso con metodi `con...()`, in inglese "wither")
- i tipi delle proprietà (`int`, `string`, `?string`, `array`) sono controllati da PHP

# Esempio
```php
<?php
class Denaro {
    public function __construct(public readonly int $centesimi) {}
    public function piu(Denaro $altro): Denaro {
        return new Denaro($this->centesimi + $altro->centesimi);
    }
}
```

# Esercizio
Scrivi la classe immutabile `Colore` con le proprietà readonly `r`, `g`, `b` (interi 0-255), il metodo `esadecimale()` che restituisce ad esempio `"#ff8000"`, e il metodo `piuChiaro($quanto)` che restituisce un **nuovo** colore con ogni componente aumentata (massimo 255).

# Codice
```php
<?php
class Colore {
}
```

# Test
```php
$c = new Colore(255, 128, 0);
eq("esadecimale", $c->esadecimale(), "#ff8000");
$chiaro = $c->piuChiaro(100);
eq("più chiaro", [$chiaro->r, $chiaro->g, $chiaro->b], [255, 228, 100]);
eq("originale intatto", $c->g, 128);
try {
    $c->r = 0;
    check("readonly", false, "doveva essere impossibile modificare r");
} catch (Error $e) {
    check("readonly", true);
}
```

# Suggerimenti
1. `public function __construct(public readonly int $r, public readonly int $g, public readonly int $b) {}`
2. Per l'esadecimale: `sprintf("#%02x%02x%02x", $this->r, $this->g, $this->b)`.
3. `piuChiaro` restituisce `new Colore(min(255, $this->r + $quanto), ...)`.

# Soluzione
```php
<?php
class Colore {
    public function __construct(
        public readonly int $r,
        public readonly int $g,
        public readonly int $b,
    ) {}

    public function esadecimale(): string {
        return sprintf("#%02x%02x%02x", $this->r, $this->g, $this->b);
    }

    public function piuChiaro(int $quanto): Colore {
        return new Colore(min(255, $this->r + $quanto), min(255, $this->g + $quanto), min(255, $this->b + $quanto));
    }
}
```
