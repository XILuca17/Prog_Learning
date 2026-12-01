---
title: Enum
type: order
xp: 30
---

# Spiegazione
Dalla versione 8.1 PHP ha gli **enum**: un tipo con un insieme fisso di valori.

```php
<?php
enum Stato: string {          // "backed enum": ogni caso ha un valore
    case Bozza = "bozza";
    case Pubblicato = "pubblicato";

    public function etichetta(): string {
        return match ($this) {
            Stato::Bozza => "In lavorazione",
            Stato::Pubblicato => "Online",
        };
    }
}

$s = Stato::from("bozza");     // dal valore al caso (errore se non esiste)
$t = Stato::tryFrom("boh");    // null se non esiste
echo $s->value, " ", $s->name; // bozza Bozza
```

`Stato::cases()` restituisce tutti i casi. Gli enum rendono impossibili i valori sbagliati.

# Esempio
```php
<?php
enum Seme { case Cuori; case Picche; }
var_dump(Seme::Cuori === Seme::Cuori);   // bool(true)
```

# Esercizio
Riordina le righe dell'enum `Taglia`: ha i valori `"S"`, `"M"`, `"L"` e il metodo `prezzo()` che restituisce 10, 12 e 15.

# Codice
```php
<?php
enum Taglia: string {
    case Piccola = "S";
    case Media = "M";
    case Grande = "L";
    public function prezzo(): int {
        return match ($this) {
            Taglia::Piccola => 10,
            Taglia::Media => 12,
            Taglia::Grande => 15,
        };
    }
}
```

# Test
```php
eq("da valore", Taglia::from("M")->prezzo(), 12);
eq("nome", Taglia::Grande->name, "Grande");
eq("valore sconosciuto", Taglia::tryFrom("XL"), null);
eq("tutti i valori", array_map(fn($t) => $t->value, Taglia::cases()), ["S", "M", "L"]);
```

# Suggerimenti
1. Dopo l'apertura dell'enum vengono i tre `case`, nell'ordine S, M, L.
2. Poi il metodo, che contiene il `return match`.
3. Le righe del `match` vanno in ordine e si chiudono con `};`, poi `}` per il metodo e `}` per l'enum.

# Soluzione
```php
<?php
enum Taglia: string {
    case Piccola = "S";
    case Media = "M";
    case Grande = "L";
    public function prezzo(): int {
        return match ($this) {
            Taglia::Piccola => 10,
            Taglia::Media => 12,
            Taglia::Grande => 15,
        };
    }
}
```
