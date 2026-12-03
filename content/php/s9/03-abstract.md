---
title: "Classi astratte"
type: code
xp: 25
---

# Spiegazione
Una classe `abstract` non si crea con `new`: è una base. I suoi metodi `abstract` non hanno corpo e le sottoclassi **devono** scriverli.

```php
abstract class Nemico {
    public function __construct(public string $nome) {}
    abstract public function danno(): int;
    public function descrivi(): string {
        return "{$this->nome} fa {$this->danno()} danni";
    }
}
```

# Esempio
```php
<?php
abstract class Veicolo {
    abstract public function ruote(): int;
}
class Auto extends Veicolo {
    public function ruote(): int { return 4; }
}
echo (new Auto())->ruote() . "\n";
```

# Esercizio
Data la classe astratta `Nemico` (già scritta), crea `Slime` (danno 2) e `Drago` (danno 30, ma 60 se il nome contiene `"Antico"`).

# Codice
```php
<?php
abstract class Nemico {
    public function __construct(public string $nome) {}

    abstract public function danno(): int;

    public function descrivi(): string {
        return "{$this->nome} fa {$this->danno()} danni";
    }
}

// scrivi qui Slime e Drago
```

# Test
```php
eq("slime", (new Slime("Blob"))->descrivi(), "Blob fa 2 danni");
eq("drago", (new Drago("Fumo"))->danno(), 30);
eq("antico", (new Drago("Drago Antico"))->danno(), 60);
```

# Suggerimenti
1. `class Slime extends Nemico { public function danno(): int { return 2; } }`
2. Nel Drago usa `str_contains`.

# Soluzione
```php
<?php
abstract class Nemico {
    public function __construct(public string $nome) {}

    abstract public function danno(): int;

    public function descrivi(): string {
        return "{$this->nome} fa {$this->danno()} danni";
    }
}

class Slime extends Nemico {
    public function danno(): int {
        return 2;
    }
}

class Drago extends Nemico {
    public function danno(): int {
        return str_contains($this->nome, "Antico") ? 60 : 30;
    }
}
```
