---
title: "Proprietà nel costruttore"
type: code
xp: 25
---

# Spiegazione
Scorciatoia di PHP 8: scrivendo la visibilità davanti ai parametri del costruttore, le proprietà vengono **create e assegnate da sole** (*constructor promotion*):

```php
class Punto {
    public function __construct(
        public int $x,
        public int $y,
    ) {}
}
$p = new Punto(3, 4);
```

# Esempio
```php
<?php
class Carta {
    public function __construct(public string $seme, public int $valore) {}
}
$c = new Carta("cuori", 7);
echo "{$c->valore} di {$c->seme}\n";
```

# Esercizio
Crea la classe `Mostro` con il costruttore promosso `(public string $nome, public int $livello = 1)` e il metodo `descrivi(): string` che restituisce ad esempio `"Slime (lv 3)"`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("descrizione", (new Mostro("Slime", 3))->descrivi(), "Slime (lv 3)");
eq("livello predefinito", (new Mostro("Topo"))->livello, 1);
```

# Suggerimenti
1. `public function __construct(public string $nome, public int $livello = 1) {}`
2. Interpolazione con `{$this->nome}`.

# Soluzione
```php
<?php
class Mostro {
    public function __construct(public string $nome, public int $livello = 1) {}

    public function descrivi(): string {
        return "{$this->nome} (lv {$this->livello})";
    }
}
```
