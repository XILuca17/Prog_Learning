---
title: "Boss: il Re Spettro dei server"
type: boss
xp: 120
---

# Spiegazione
L'ultimo boss di PHP: una piccola API che riceve JSON e risponde in JSON.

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
Crea l'eccezione `RichiestaNonValida` e `leggiRichiesta(string $json): array`: decodifica il JSON; se non è valido **o** manca la chiave `"azione"`, lancia `RichiestaNonValida`.

# Test 1
```php
eq("valida", leggiRichiesta('{"azione":"somma","numeri":[1,2]}')["azione"], "somma");
$e1 = false;
try { leggiRichiesta("{rotto"); } catch (RichiestaNonValida $e) { $e1 = true; }
check("json rotto", $e1, "JSON non valido → RichiestaNonValida");
$e2 = false;
try { leggiRichiesta('{"x":1}'); } catch (RichiestaNonValida $e) { $e2 = true; }
check("senza azione", $e2, "manca azione → RichiestaNonValida");
```

# Suggerimenti 1
1. Cattura `JsonException` e rilancia `RichiestaNonValida`.
2. `if (!isset($dati["azione"]))`

# Fase 2
Scrivi `esegui(array $r): int|float` con `match` sull'azione: `"somma"` → somma dei numeri, `"massimo"` → il massimo; altrimenti lancia `RichiestaNonValida`.

# Test 2
```php
eq("somma", esegui(["azione" => "somma", "numeri" => [1, 2, 3]]), 6);
eq("massimo", esegui(["azione" => "massimo", "numeri" => [4, 9]]), 9);
$e3 = false;
try { esegui(["azione" => "vola", "numeri" => []]); } catch (RichiestaNonValida $e) { $e3 = true; }
check("azione sconosciuta", $e3);
```

# Suggerimenti 2
1. `match ($r["azione"]) { "somma" => array_sum(...), ... }`
2. Nel `default` puoi scrivere `throw new RichiestaNonValida(...)` (in PHP 8 throw è un'espressione).

# Fase 3
Scrivi `rispondi(string $json): string`: restituisce il JSON `{"ok":true,"risultato":N}` oppure, per qualsiasi `RichiestaNonValida`, `{"ok":false}`.

# Test 3
```php
eq("ok", rispondi('{"azione":"somma","numeri":[2,3]}'), '{"ok":true,"risultato":5}');
eq("errore", rispondi("boh"), '{"ok":false}');
```

# Suggerimenti 3
1. `try { ... } catch (RichiestaNonValida $e) { ... }`
2. `json_encode(["ok" => true, "risultato" => $n])`

# Suggerimenti
1. Cattura `JsonException` e rilancia `RichiestaNonValida`.
2. `if (!isset($dati["azione"]))`

# Soluzione
```php
<?php
class RichiestaNonValida extends Exception {}

function leggiRichiesta(string $json): array {
    try {
        $dati = json_decode($json, true, 512, JSON_THROW_ON_ERROR);
    } catch (JsonException $e) {
        throw new RichiestaNonValida("json non valido");
    }
    if (!is_array($dati) || !isset($dati["azione"])) {
        throw new RichiestaNonValida("manca azione");
    }
    return $dati;
}

function esegui(array $r): int|float {
    return match ($r["azione"]) {
        "somma" => array_sum($r["numeri"]),
        "massimo" => max($r["numeri"]),
        default => throw new RichiestaNonValida("azione sconosciuta"),
    };
}

function rispondi(string $json): string {
    try {
        return json_encode(["ok" => true, "risultato" => esegui(leggiRichiesta($json))]);
    } catch (RichiestaNonValida $e) {
        return json_encode(["ok" => false]);
    }
}
```
