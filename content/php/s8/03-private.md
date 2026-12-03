---
title: "Proteggere i dati: private"
type: code
xp: 25
---

# Spiegazione
- `public`: accessibile da fuori
- `private`: solo **dentro** la classe

Così i dati si cambiano solo tramite metodi che controllano che tutto sia valido.

```php
class Conto {
    private int $saldo = 0;
    public function saldo(): int { return $this->saldo; }
}
```

# Esempio
```php
<?php
class Segreto {
    private int $codice = 42;
    public function rivela(): int {
        return $this->codice;
    }
}
echo (new Segreto())->rivela() . "\n";
```

# Esercizio
Crea la classe `Salvadanaio` con `private int $monete = 0`, il metodo `inserisci(int $n): void` (ignora i numeri non positivi) e `totale(): int`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
$s = new Salvadanaio();
$s->inserisci(5);
$s->inserisci(-3);
eq("totale", $s->totale(), 5);
check("monete private", (new ReflectionProperty("Salvadanaio", "monete"))->isPrivate(), "la proprietà monete deve essere private");
```

# Suggerimenti
1. `private int $monete = 0;`
2. Controlla `$n > 0` prima di aggiungere.

# Soluzione
```php
<?php
class Salvadanaio {
    private int $monete = 0;

    public function inserisci(int $n): void {
        if ($n > 0) {
            $this->monete += $n;
        }
    }

    public function totale(): int {
        return $this->monete;
    }
}
```
