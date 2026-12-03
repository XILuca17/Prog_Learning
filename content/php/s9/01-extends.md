---
title: "Ereditarietà: extends"
type: code
xp: 25
---

# Spiegazione
Con `extends` una classe eredita proprietà e metodi di un'altra e può ridefinirne alcuni. `parent::` chiama la versione della classe madre.

```php
class Animale {
    public function verso(): string { return "..."; }
}
class Gatto extends Animale {
    public function verso(): string { return "miao"; }
}
```

# Esempio
```php
<?php
class A {
    public function saluta(): string { return "ciao"; }
}
class B extends A {
    public function saluta(): string { return parent::saluta() . "!"; }
}
echo (new B())->saluta() . "\n";
```

# Esercizio
Data la classe `Arma` (già scritta), crea `Spada` (danno 10) e `Arco` (danno 6) che la estendono ridefinendo `danno()`.

# Codice
```php
<?php
class Arma {
    public function danno(): int {
        return 1;
    }

    public function descrivi(): string {
        return "danno " . $this->danno();
    }
}

// scrivi qui Spada e Arco
```

# Test
```php
eq("spada", (new Spada())->danno(), 10);
eq("arco", (new Arco())->descrivi(), "danno 6");
check("Spada è un'Arma", new Spada() instanceof Arma);
```

# Suggerimenti
1. `class Spada extends Arma { ... }`
2. `descrivi` è ereditato.

# Soluzione
```php
<?php
class Arma {
    public function danno(): int {
        return 1;
    }

    public function descrivi(): string {
        return "danno " . $this->danno();
    }
}

class Spada extends Arma {
    public function danno(): int {
        return 10;
    }
}

class Arco extends Arma {
    public function danno(): int {
        return 6;
    }
}
```
