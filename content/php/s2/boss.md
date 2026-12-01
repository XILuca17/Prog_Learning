---
title: "Boss: il parser di CSV"
type: boss
xp: 120
---

# Spiegazione
Il Mercante dei File arriva con un carico di dati in formato **CSV** (valori separati da virgole). Per sconfiggerlo dovrai trasformarli, filtrarli e riassumerli con **stringhe, array, funzioni anonime e match**.

# Esempio
```php
<?php
$righe = explode("\n", "a,1\nb,2");
$coppie = array_map(fn($r) => explode(",", $r), $righe);
```

# Esercizio
Il CSV ha un'intestazione nella prima riga, ad esempio:

```output
nome,classe,oro
Ada,maga,120
Bob,guerriero,80
```

# Codice
```php
<?php
function leggiCsv(string $testo): array {
    return [];
}

function filtra(array $righe, string $campo, string $valore): array {
    return [];
}

function riassunto(array $righe): string {
    return "";
}
```

# Fase 1
`leggiCsv($testo)` restituisce un array di righe; ogni riga è un array associativo intestazione → valore (spazi ai lati rimossi). Le righe vuote vanno ignorate.

# Test 1
```php
$csv = "nome,classe,oro\nAda, maga ,120\n\nBob,guerriero,80\n";
eq("righe", leggiCsv($csv), [
    ["nome" => "Ada", "classe" => "maga", "oro" => "120"],
    ["nome" => "Bob", "classe" => "guerriero", "oro" => "80"],
]);
eq("solo intestazione", leggiCsv("a,b"), []);
```

# Fase 2
`filtra($righe, $campo, $valore)` restituisce solo le righe in cui quel campo ha quel valore (senza distinguere maiuscole e minuscole), rinumerate da 0.

# Test 2
```php
$r = [["nome" => "Ada", "classe" => "maga"], ["nome" => "Bob", "classe" => "guerriero"], ["nome" => "Cid", "classe" => "Maga"]];
eq("maghe", array_column(filtra($r, "classe", "maga"), "nome"), ["Ada", "Cid"]);
eq("nessuno", filtra($r, "classe", "ladro"), []);
```

# Fase 3
`riassunto($righe)` restituisce `"N eroi, oro totale X, il più ricco è NOME (rango)"`, dove il rango si calcola con `match` sull'oro del più ricco: `"leggenda"` da 1000, `"ricco"` da 100, `"povero"` sotto. Con zero righe restituisce `"nessun eroe"`.

# Test 3
```php
$r = [["nome" => "Ada", "oro" => "120"], ["nome" => "Bob", "oro" => "80"]];
eq("riassunto", riassunto($r), "2 eroi, oro totale 200, il più ricco è Ada (ricco)");
eq("leggenda", riassunto([["nome" => "Re", "oro" => "5000"]]), "1 eroi, oro totale 5000, il più ricco è Re (leggenda)");
eq("vuoto", riassunto([]), "nessun eroe");
```

# Suggerimenti
1. In `leggiCsv`: `explode("\n", trim($testo))`, la prima riga dà le intestazioni; per ogni altra riga non vuota usa `array_combine($intestazioni, array_map("trim", explode(",", $riga)))`.
2. In `filtra`: `array_values(array_filter($righe, fn($r) => strtolower($r[$campo]) === strtolower($valore)))`.
3. In `riassunto` trova il più ricco con un `foreach` (o `usort`), somma con `array_sum(array_column($righe, "oro"))` e usa `match (true) { $oro >= 1000 => "leggenda", ... }`.

# Soluzione
```php
<?php
function leggiCsv(string $testo): array {
    $righe = explode("\n", trim($testo));
    $intestazioni = array_map("trim", explode(",", array_shift($righe)));
    $risultato = [];
    foreach ($righe as $riga) {
        if (trim($riga) === "") continue;
        $risultato[] = array_combine($intestazioni, array_map("trim", explode(",", $riga)));
    }
    return $risultato;
}

function filtra(array $righe, string $campo, string $valore): array {
    return array_values(array_filter($righe, fn($r) => strtolower($r[$campo]) === strtolower($valore)));
}

function riassunto(array $righe): string {
    if (count($righe) === 0) return "nessun eroe";
    $ricco = $righe[0];
    foreach ($righe as $r) {
        if ((int) $r["oro"] > (int) $ricco["oro"]) $ricco = $r;
    }
    $totale = array_sum(array_map("intval", array_column($righe, "oro")));
    $oro = (int) $ricco["oro"];
    $rango = match (true) {
        $oro >= 1000 => "leggenda",
        $oro >= 100 => "ricco",
        default => "povero",
    };
    return count($righe) . " eroi, oro totale $totale, il più ricco è {$ricco["nome"]} ($rango)";
}
```
