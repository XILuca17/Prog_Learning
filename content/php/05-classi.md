---
title: Classi e oggetti
type: order
xp: 30
---

# Spiegazione
Una **classe** è uno stampo per creare oggetti:

```php
<?php
class Gatto {
    public string $nome;
    public function __construct(string $nome) {
        $this->nome = $nome;
    }
    public function miagola(): string {
        return "{$this->nome}: miao!";
    }
}
$g = new Gatto("Pixel");
echo $g->miagola();
```

- le proprietà e i metodi si raggiungono con la freccia `->`
- `$this` è l'oggetto stesso
- `__construct` viene chiamato da `new`

# Esempio
```php
<?php
class Punto {
    public function __construct(public int $x = 0, public int $y = 0) {}
}
$p = new Punto(2, 3);
echo $p->x + $p->y;
```

# Esercizio
Riordina le righe per creare la classe `Conto` con un saldo che parte da 0, un metodo `versa($euro)` e un metodo `saldo()` che lo restituisce.

# Codice
```php
<?php
class Conto {
    private int $saldo = 0;
    public function versa(int $euro): void {
        $this->saldo += $euro;
    }
    public function saldo(): int {
        return $this->saldo;
    }
}
```

# Test
```php
$c = new Conto();
eq("parte da 0", $c->saldo(), 0);
$c->versa(15);
$c->versa(5);
eq("dopo due versamenti", $c->saldo(), 20);
```

# Suggerimenti
1. La prima riga è `<?php`, poi `class Conto {`.
2. La proprietà `$saldo` va dichiarata subito dopo l'apertura della classe.
3. Ogni metodo: apertura con `public function`, corpo, `}` con lo stesso rientro.

# Soluzione
```php
<?php
class Conto {
    private int $saldo = 0;
    public function versa(int $euro): void {
        $this->saldo += $euro;
    }
    public function saldo(): int {
        return $this->saldo;
    }
}
```
