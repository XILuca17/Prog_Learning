---
title: Statici, self e static
type: bug
xp: 30
---

# Spiegazione
I membri `static` appartengono alla **classe**, non ai singoli oggetti:

```php
<?php
class Contatore {
    public static int $totale = 0;
    public static function incrementa(): void { self::$totale++; }
}
Contatore::incrementa();       // si chiamano con ::
```

- `self::` indica la classe in cui il codice è **scritto**
- `static::` indica la classe **effettiva** dell'oggetto o della chiamata (*late static binding*): è quello che serve nei metodi "fabbrica" ereditati
- `parent::` chiama il metodo della classe genitore
- `const` dichiara costanti di classe: `self::MAX`

# Esempio
```php
<?php
class Modello {
    public static function crea(): static { return new static(); }
}
class Utente extends Modello {}
echo get_class(Utente::crea());   // Utente
```

# Esercizio
`Nemico::crea()` deve restituire un oggetto della classe su cui viene chiamato (per esempio `Drago::crea()` deve dare un `Drago`), e ogni creazione deve aumentare il contatore comune `Nemico::$creati`. Correggi i bug.

# Codice
```php
<?php
class Nemico {
    public static int $creati = 0;
    const VITA = 10;

    public function vita(): int {
        return self::VITA;
    }

    public static function crea(): Nemico {
        $this->creati++;
        return new self();
    }
}

class Drago extends Nemico {
    const VITA = 300;

    public function vita(): int {
        return static::VITA;
    }
}
```

# Test
```php
$prima = Nemico::$creati;
$d = Drago::crea();
eq("classe giusta", get_class($d), "Drago");
eq("vita del drago", $d->vita(), 300);
eq("vita base", Nemico::crea()->vita(), 10);
eq("contatore", Nemico::$creati - $prima, 2);
```

# Suggerimenti
1. In un metodo statico non esiste `$this`: per una proprietà statica si scrive `self::$creati` (o `static::$creati`).
2. `new self()` crea sempre un `Nemico`; per creare la classe effettiva serve `new static()`.

# Soluzione
```php
<?php
class Nemico {
    public static int $creati = 0;
    const VITA = 10;

    public function vita(): int {
        return self::VITA;
    }

    public static function crea(): static {
        self::$creati++;
        return new static();
    }
}

class Drago extends Nemico {
    const VITA = 300;

    public function vita(): int {
        return static::VITA;
    }
}
```
