---
title: "Metodi"
type: code
xp: 25
---

# Spiegazione
I **metodi** sono funzioni della classe che lavorano sui dati con `$this`:

```php
class Conto {
    public int $saldo = 0;
    public function deposita(int $x): void {
        $this->saldo += $x;
    }
}
```

# Esempio
```php
<?php
class Contatore {
    public int $n = 0;
    public function clic(): void {
        $this->n++;
    }
}
$c = new Contatore();
$c->clic();
echo $c->n . "\n";
```

# Esercizio
Crea la classe `Eroe` (costruttore con il nome, `vita` 100) e il metodo `colpito(int $danno): int` che toglie vita (minimo 0) e restituisce la vita rimasta.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
$e = new Eroe("Ada");
eq("colpo", $e->colpito(30), 70);
eq("minimo 0", $e->colpito(500), 0);
```

# Suggerimenti
1. Nel metodo usa `$this->vita`.
2. `max(0, $this->vita - $danno)`

# Soluzione
```php
<?php
class Eroe {
    public string $nome;
    public int $vita = 100;

    public function __construct(string $nome) {
        $this->nome = $nome;
    }

    public function colpito(int $danno): int {
        $this->vita = max(0, $this->vita - $danno);
        return $this->vita;
    }
}
```
