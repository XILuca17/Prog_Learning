---
title: "JSON"
type: code
xp: 25
---

# Spiegazione
**JSON** è il formato di testo per scambiare dati:

```php
$testo = json_encode(["nome" => "Ada", "lv" => 3]);   // {"nome":"Ada","lv":3}
$dati = json_decode($testo, true);                      // true = array associativo
```

Con il flag `JSON_THROW_ON_ERROR`, un JSON non valido lancia `JsonException`.

# Esempio
```php
<?php
$s = json_encode([1, 2]);
echo $s . " " . count(json_decode($s, true)) . "\n";
```

# Esercizio
Definisci `caricaSalvataggio(string $testo): array`: decodifica il JSON in array; se non è valido restituisce `["livello" => 1]`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("valido", caricaSalvataggio('{"livello":7}'), ["livello" => 7]);
eq("rotto", caricaSalvataggio("{livello"), ["livello" => 1]);
```

# Suggerimenti
1. `json_decode($testo, true, 512, JSON_THROW_ON_ERROR)` in un `try`.
2. Cattura `JsonException`.

# Soluzione
```php
<?php
function caricaSalvataggio(string $testo): array {
    try {
        return json_decode($testo, true, 512, JSON_THROW_ON_ERROR);
    } catch (JsonException $e) {
        return ["livello" => 1];
    }
}
```
