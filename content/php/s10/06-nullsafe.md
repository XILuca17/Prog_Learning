---
title: "L'operatore ?->"
type: code
xp: 25
---

# Spiegazione
`$a?->b` è come `$a->b`, ma se `$a` è `null` dà `null` invece di un errore. Utile con dati che possono mancare:

```php
$citta = $utente?->indirizzo?->citta ?? "sconosciuta";
```

# Esempio
```php
<?php
class U {
    public function __construct(public string $nome) {}
}
$u = null;
echo ($u?->nome ?? "ospite") . "\n";
```

# Esercizio
Data la classe `Giocatore` (con una `?Gilda $gilda` che può mancare), definisci `nomeGilda(?Giocatore $g): string` che restituisce il nome della gilda o `"nessuna"`, usando `?->` e `??`.

# Codice
```php
<?php
class Gilda {
    public function __construct(public string $nome) {}
}

class Giocatore {
    public function __construct(public ?Gilda $gilda = null) {}
}

// scrivi qui nomeGilda
```

# Test
```php
eq("con gilda", nomeGilda(new Giocatore(new Gilda("Draghi"))), "Draghi");
eq("senza gilda", nomeGilda(new Giocatore()), "nessuna");
eq("senza giocatore", nomeGilda(null), "nessuna");
```

# Suggerimenti
1. `$g?->gilda?->nome`
2. Poi `?? "nessuna"`.

# Soluzione
```php
<?php
class Gilda {
    public function __construct(public string $nome) {}
}

class Giocatore {
    public function __construct(public ?Gilda $gilda = null) {}
}

function nomeGilda(?Giocatore $g): string {
    return $g?->gilda?->nome ?? "nessuna";
}
```
