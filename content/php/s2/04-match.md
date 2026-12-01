---
title: match e operatori moderni
type: fill
xp: 30
---

# Spiegazione
PHP 8 ha introdotto strumenti molto comodi:

**match** è uno `switch` migliore: usa il confronto stretto (`===`), restituisce un valore e non serve `break`.

```php
<?php
$tipo = match (true) {
    $eta < 13 => "bambino",
    $eta < 18 => "ragazzo",
    default => "adulto",
};
```

- `??` (null coalescing): `$nome = $_GET["nome"] ?? "ospite";`
- `?->` (nullsafe): `$utente?->indirizzo?->citta` restituisce `null` invece di dare errore
- `<=>` (astronave): confronta e restituisce -1, 0 o 1
- parametri con nome: `str_pad(string: "7", length: 3, pad_string: "0", pad_type: STR_PAD_LEFT)`

# Esempio
```php
<?php
echo match (3) { 1, 2 => "pochi", 3, 4 => "alcuni", default => "tanti" };   // alcuni
```

# Esercizio
Completa la funzione `voto($punti)` che restituisce una lettera: `A` da 90 in su, `B` da 75, `C` da 60, `F` altrimenti; e `etichetta($utente)` che restituisce il soprannome se esiste, altrimenti il nome, altrimenti `"anonimo"`.

# Codice
```php
<?php
function voto(int $punti): string {
    return ___ (true) {
        $punti >= 90 => "A",
        $punti >= 75 => "B",
        $punti >= 60 => "C",
        ___ => "F",
    };
}

function etichetta(array $utente): string {
    return $utente["soprannome"] ___ $utente["nome"] ___ "anonimo";
}
```

# Test
```php
eq("A", voto(95), "A");
eq("B", voto(75), "B");
eq("F", voto(10), "F");
eq("soprannome", etichetta(["nome" => "Ada", "soprannome" => "Lady"]), "Lady");
eq("nome", etichetta(["nome" => "Bob"]), "Bob");
eq("anonimo", etichetta([]), "anonimo");
```

# Suggerimenti
1. L'espressione si apre con `match`.
2. Il caso "tutti gli altri" è `default`.
3. Per usare un valore di riserva quando una chiave manca si usa `??` (anche più volte di fila).

# Soluzione
```php
<?php
function voto(int $punti): string {
    return match (true) {
        $punti >= 90 => "A",
        $punti >= 75 => "B",
        $punti >= 60 => "C",
        default => "F",
    };
}

function etichetta(array $utente): string {
    return $utente["soprannome"] ?? $utente["nome"] ?? "anonimo";
}
```
