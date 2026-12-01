---
title: Interfacce e classi astratte
type: fill
xp: 30
---

# Spiegazione
Un'**interfaccia** è un contratto: elenca i metodi che una classe **deve** avere.

```php
<?php
interface Forma {
    public function area(): float;
}
class Quadrato implements Forma {
    public function __construct(private float $lato) {}
    public function area(): float { return $this->lato ** 2; }
}
```

Una **classe astratta** può contenere codice comune e metodi `abstract` da completare nelle sottoclassi; non si può istanziare con `new`.

Una classe può estendere (`extends`) una sola classe ma implementare (`implements`) tante interfacce. Con `instanceof` controlli se un oggetto rispetta un'interfaccia.

# Esempio
```php
<?php
abstract class Animale {
    abstract public function verso(): string;
    public function parla(): string { return static::class . ": " . $this->verso(); }
}
```

# Esercizio
Completa la gerarchia: l'interfaccia `Pagamento`, la classe astratta `PagamentoBase` che implementa la commissione comune e le due sottoclassi.

# Codice
```php
<?php
___ Pagamento {
    public function totale(float $importo): float;
}

abstract class PagamentoBase ___ Pagamento {
    abstract protected function percentuale(): float;

    public function totale(float $importo): float {
        return round($importo * (1 + $this->percentuale() / 100), 2);
    }
}

class Carta ___ PagamentoBase {
    protected function percentuale(): float { return 2.5; }
}

class Bonifico extends PagamentoBase {
    protected function ___(): float { return 0; }
}
```

# Test
```php
eq("carta", (new Carta())->totale(100), 102.5);
eq("bonifico", (new Bonifico())->totale(100), 100.0);
check("interfaccia", new Carta() instanceof Pagamento);
```

# Suggerimenti
1. Un contratto si dichiara con la parola `interface`.
2. Una classe che rispetta un'interfaccia usa `implements`; una che eredita da una classe usa `extends`.
3. Il metodo astratto da completare si chiama `percentuale`.

# Soluzione
```php
<?php
interface Pagamento {
    public function totale(float $importo): float;
}

abstract class PagamentoBase implements Pagamento {
    abstract protected function percentuale(): float;

    public function totale(float $importo): float {
        return round($importo * (1 + $this->percentuale() / 100), 2);
    }
}

class Carta extends PagamentoBase {
    protected function percentuale(): float { return 2.5; }
}

class Bonifico extends PagamentoBase {
    protected function percentuale(): float { return 0; }
}
```
