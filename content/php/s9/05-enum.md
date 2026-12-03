---
title: "Enumerazioni: enum"
type: code
xp: 25
---

# Spiegazione
Un `enum` elenca un insieme fisso di valori possibili. Gli enum "backed" hanno anche un valore (stringa o intero) e possono avere metodi:

```php
enum Seme: string {
    case Cuori = "C";
    case Picche = "P";

    public function colore(): string {
        return match ($this) {
            Seme::Cuori => "rosso",
            Seme::Picche => "nero",
        };
    }
}
Seme::from("C");   // Seme::Cuori
```

# Esempio
```php
<?php
enum Livello: int {
    case Facile = 1;
    case Difficile = 3;
}
echo Livello::Difficile->value . "\n";
```

# Esercizio
Crea `enum Rarita: string` con i casi `Comune = "comune"`, `Raro = "raro"`, `Epico = "epico"` e il metodo `valore(): int` (1, 5, 20).

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("comune", Rarita::Comune->valore(), 1);
eq("da stringa", Rarita::from("epico")->valore(), 20);
eq("valore", Rarita::Raro->value, "raro");
```

# Suggerimenti
1. `enum Rarita: string { case Comune = "comune"; ... }`
2. Nel metodo `match ($this)`.

# Soluzione
```php
<?php
enum Rarita: string {
    case Comune = "comune";
    case Raro = "raro";
    case Epico = "epico";

    public function valore(): int {
        return match ($this) {
            Rarita::Comune => 1,
            Rarita::Raro => 5,
            Rarita::Epico => 20,
        };
    }
}
```
