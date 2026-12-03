---
title: "Boss: l'arena degli oggetti"
type: boss
xp: 120
---

# Spiegazione
Nell'arena combattono oggetti.

# Esempio
```php
<?php
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```php
<?php
// scrivi qui
```

# Fase 1
Crea `Combattente` con costruttore promosso `(public string $nome, public int $vita, public int $forza)`, i metodi `vivo(): bool`, `subisci(int $d): void` (vita minima 0) e `colpisci(Combattente $altro): void`.

# Test 1
```php
$a = new Combattente("A", 30, 10);
$b = new Combattente("B", 15, 4);
$a->colpisci($b);
eq("colpo", $b->vita, 5);
$a->colpisci($b);
eq("minimo 0", $b->vita, 0);
eq("sconfitto", $b->vivo(), false);
```

# Suggerimenti 1
1. `$altro->subisci($this->forza);`
2. `$this->vita = max(0, $this->vita - $d);`

# Fase 2
Aggiungi una proprietà **statica** `$colpiTotali` che conta tutti i colpi dati da qualsiasi combattente.

# Test 2
```php
Combattente::$colpiTotali = 0;
$x = new Combattente("X", 10, 1);
$y = new Combattente("Y", 10, 1);
$x->colpisci($y);
$y->colpisci($x);
eq("colpi", Combattente::$colpiTotali, 2);
```

# Suggerimenti 2
1. `public static int $colpiTotali = 0;`
2. In `colpisci`: `self::$colpiTotali++;`

# Fase 3
Scrivi la funzione `duello(Combattente $a, Combattente $b): string`: colpiscono a turno (prima `$a`) finché uno cade; restituisce il nome del vincitore.

# Test 3
```php
eq("duello", duello(new Combattente("Ada", 20, 8), new Combattente("Bob", 30, 5)), "Ada");
```

# Suggerimenti 3
1. `while ($a->vivo() && $b->vivo())`
2. Controlla `$b->vivo()` prima che risponda.

# Suggerimenti
1. `$altro->subisci($this->forza);`
2. `$this->vita = max(0, $this->vita - $d);`

# Soluzione
```php
<?php
class Combattente {
    public static int $colpiTotali = 0;

    public function __construct(public string $nome, public int $vita, public int $forza) {}

    public function vivo(): bool {
        return $this->vita > 0;
    }

    public function subisci(int $d): void {
        $this->vita = max(0, $this->vita - $d);
    }

    public function colpisci(Combattente $altro): void {
        self::$colpiTotali++;
        $altro->subisci($this->forza);
    }
}

function duello(Combattente $a, Combattente $b): string {
    while ($a->vivo() && $b->vivo()) {
        $a->colpisci($b);
        if ($b->vivo()) {
            $b->colpisci($a);
        }
    }
    return $a->vivo() ? $a->nome : $b->nome;
}
```
