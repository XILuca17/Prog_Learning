---
title: Trait
type: predict
xp: 30
---

# Spiegazione
Un **trait** è un pezzo di codice riutilizzabile che si "incolla" dentro più classi con `use`. Serve a condividere comportamenti tra classi che non hanno un genitore comune.

```php
<?php
trait Saluta {
    public function ciao(): string {
        return "Ciao da " . $this->nome;
    }
}

class Robot {
    use Saluta;
    public function __construct(public string $nome) {}
}
```

Una classe può usare più trait. Dentro un trait, `self::class` è la classe che lo usa e `static::class` la classe dell'oggetto effettivo.

# Esempio
```php
<?php
trait ConId {
    private static int $prossimo = 1;
    public int $id;
    public function assegnaId(): void { $this->id = self::$prossimo++; }
}
```

# Esercizio
Prevedi esattamente cosa stampa il programma.

# Codice
```php
<?php
trait Contabile {
    private int $conteggio = 0;
    public function conta(): int {
        return ++$this->conteggio;
    }
}

trait Descrivibile {
    public function descrivi(): string {
        return static::class . "#" . $this->conta();
    }
}

class Spada {
    use Contabile, Descrivibile;
}

class Scudo {
    use Contabile;
}

$s = new Spada();
$s->conta();
echo $s->descrivi(), "\n";
$t = new Scudo();
echo $t->conta(), " ", $t->conta(), "\n";
echo $s->conta(), "\n";
echo implode(",", class_uses($s)), "\n";
```

# Suggerimenti
1. Ogni oggetto ha il suo `$conteggio`: la spada arriva a 2 quando chiama `descrivi()`.
2. Lo scudo ha un contatore separato che parte da 0.
3. `class_uses` restituisce i nomi dei trait usati dalla classe, nell'ordine in cui sono dichiarati.

# Soluzione
```
Spada#2
1 2
3
Contabile,Descrivibile
```
