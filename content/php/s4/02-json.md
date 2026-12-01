---
title: JSON in PHP
type: code
xp: 30
---

# Spiegazione
PHP converte facilmente tra array e JSON:

```php
<?php
$dati = ["nome" => "Ada", "linguaggi" => ["PHP", "SQL"]];
$json = json_encode($dati);                 // {"nome":"Ada","linguaggi":["PHP","SQL"]}
$di_nuovo = json_decode($json, true);       // true = array associativi invece di oggetti
```

Opzioni utili di `json_encode`: `JSON_PRETTY_PRINT` (leggibile), `JSON_UNESCAPED_UNICODE` (lascia gli accenti come sono).

Se il JSON è rotto, `json_decode` restituisce `null`. Con `JSON_THROW_ON_ERROR` lancia invece una `JsonException`: molto più sicuro!

```php
<?php
$dati = json_decode($testo, true, flags: JSON_THROW_ON_ERROR);
```

# Esempio
```php
<?php
echo json_encode(["città" => "Città"], JSON_UNESCAPED_UNICODE);   // {"città":"Città"}
```

# Esercizio
Scrivi `aggiornaPunteggi(string $json, string $nome, int $punti): string`: legge un JSON con un oggetto `nome → punti`, aggiunge i punti al giocatore (nuovo o esistente) e restituisce il nuovo JSON con le chiavi in ordine alfabetico e gli accenti non codificati. Se il JSON in ingresso non è valido, restituisce `"errore"`.

# Codice
```php
<?php
function aggiornaPunteggi(string $json, string $nome, int $punti): string {
    return "";
}
```

# Test
```php
eq("aggiunge", aggiornaPunteggi('{"Bob":3}', "Ada", 5), '{"Ada":5,"Bob":3}');
eq("somma", aggiornaPunteggi('{"Ada":5}', "Ada", 2), '{"Ada":7}');
eq("accenti", aggiornaPunteggi('{}', "Niccolò", 1), '{"Niccolò":1}');
eq("json rotto", aggiornaPunteggi('{rotto', "Ada", 1), "errore");
```

# Suggerimenti
1. Usa `try { $dati = json_decode($json, true, 512, JSON_THROW_ON_ERROR); } catch (JsonException $e) { return "errore"; }`.
2. `$dati[$nome] = ($dati[$nome] ?? 0) + $punti;` e poi `ksort($dati);`.
3. `json_encode($dati, JSON_UNESCAPED_UNICODE)`. Attenzione: un array vuoto diventa `[]`, ma qui c'è sempre almeno un giocatore.

# Soluzione
```php
<?php
function aggiornaPunteggi(string $json, string $nome, int $punti): string {
    try {
        $dati = json_decode($json, true, 512, JSON_THROW_ON_ERROR);
    } catch (JsonException $e) {
        return "errore";
    }
    $dati[$nome] = ($dati[$nome] ?? 0) + $punti;
    ksort($dati);
    return json_encode($dati, JSON_UNESCAPED_UNICODE);
}
```
