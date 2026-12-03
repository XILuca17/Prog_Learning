---
title: "Una classe e i suoi oggetti"
type: code
xp: 25
---

# Spiegazione
Una **classe** è uno stampo per creare oggetti con `new`. Le proprietà si dichiarano con il tipo; `$this` è l'oggetto stesso e `->` accede a proprietà e metodi.

```php
class Eroe {
    public string $nome;
    public int $vita = 100;

    public function __construct(string $nome) {
        $this->nome = $nome;
    }
}
$ada = new Eroe("Ada");
echo $ada->nome;
```

# Esempio
```php
<?php
class Punto {
    public int $x = 0;
    public int $y = 0;
}
$p = new Punto();
$p->x = 3;
echo $p->x . "\n";
```

# Esercizio
Crea la classe `Pozione` con le proprietà `nome` (string), `potenza` (int) e `usata` (bool, parte da `false`), e un costruttore che riceve nome e potenza.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
$p = new Pozione("cura", 20);
eq("nome", $p->nome, "cura");
eq("potenza", $p->potenza, 20);
eq("non usata", $p->usata, false);
```

# Suggerimenti
1. `public function __construct(string $nome, int $potenza)`
2. Dentro: `$this->nome = $nome;` ecc.

# Soluzione
```php
<?php
class Pozione {
    public string $nome;
    public int $potenza;
    public bool $usata = false;

    public function __construct(string $nome, int $potenza) {
        $this->nome = $nome;
        $this->potenza = $potenza;
    }
}
```
