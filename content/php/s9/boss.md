---
title: "Boss: la gilda degli eroi"
type: boss
xp: 120
---

# Spiegazione
La gilda organizza gli eroi con interfacce, enum e classi astratte.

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
Crea `enum Classe: string` (`Guerriero = "guerriero"`, `Mago = "mago"`) e l'interfaccia `Descrivibile` con `descrivi(): string`.

# Test 1
```php
eq("enum", Classe::from("mago"), Classe::Mago);
check("interfaccia", interface_exists("Descrivibile"), "serve l'interfaccia Descrivibile");
```

# Suggerimenti 1
1. `enum Classe: string { case Guerriero = "guerriero"; ... }`
2. `interface Descrivibile { public function descrivi(): string; }`

# Fase 2
Crea la classe astratta `Membro implements Descrivibile` con costruttore promosso `(public readonly string $nome, public readonly Classe $classe)`, il metodo astratto `forza(): int` e `descrivi()` che restituisce `"Ada (mago) forza 7"`. Poi `Recluta extends Membro` (forza 3) e `Veterano extends Membro` (forza 10).

# Test 2
```php
eq("recluta", (new Recluta("Ada", Classe::Mago))->descrivi(), "Ada (mago) forza 3");
eq("veterano", (new Veterano("Bob", Classe::Guerriero))->forza(), 10);
```

# Suggerimenti 2
1. `{$this->classe->value}` dà "mago".
2. Due sottoclassi con il loro `forza()`.

# Fase 3
Scrivi `perClasse(array $membri): array`: un array associativo valore della classe → somma delle forze.

# Test 3
```php
eq("per classe", perClasse([new Recluta("A", Classe::Mago), new Veterano("B", Classe::Mago), new Recluta("C", Classe::Guerriero)]), ["mago" => 13, "guerriero" => 3]);
```

# Suggerimenti 3
1. `$k = $m->classe->value;`
2. `$r[$k] = ($r[$k] ?? 0) + $m->forza();`

# Suggerimenti
1. `enum Classe: string { case Guerriero = "guerriero"; ... }`
2. `interface Descrivibile { public function descrivi(): string; }`

# Soluzione
```php
<?php
enum Classe: string {
    case Guerriero = "guerriero";
    case Mago = "mago";
}

interface Descrivibile {
    public function descrivi(): string;
}

abstract class Membro implements Descrivibile {
    public function __construct(public readonly string $nome, public readonly Classe $classe) {}

    abstract public function forza(): int;

    public function descrivi(): string {
        return "{$this->nome} ({$this->classe->value}) forza {$this->forza()}";
    }
}

class Recluta extends Membro {
    public function forza(): int {
        return 3;
    }
}

class Veterano extends Membro {
    public function forza(): int {
        return 10;
    }
}

function perClasse(array $membri): array {
    $r = [];
    foreach ($membri as $m) {
        $k = $m->classe->value;
        $r[$k] = ($r[$k] ?? 0) + $m->forza();
    }
    return $r;
}
```
