---
title: "Formattare: sprintf e number_format"
type: code
xp: 25
---

# Spiegazione
`sprintf` costruisce una stringa con dei **segnaposto**:

| | |
|---|---|
| `%s` | testo |
| `%d` | intero |
| `%.2f` | decimale con 2 cifre |
| `%05d` | intero con zeri davanti (5 cifre) |

`number_format(1234.5, 2, ",", ".")` → `"1.234,50"` (formato italiano).

# Esempio
```php
<?php
echo sprintf("%s ha %d anni e %.2f euro", "Ada", 36, 9.5) . "\n";
```

# Esercizio
Definisci `scontrino(string $cosa, float $prezzo): string` che restituisce ad esempio `"mela.......3,50 €"`: il nome, puntini fino a 11 caratteri in totale, poi il prezzo con la virgola e 2 decimali, uno spazio e `€`. (Usa `str_pad($cosa, 11, ".")` e `number_format`.)

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("mela", scontrino("mela", 3.5), "mela.......3,50 €");
eq("spada", scontrino("spada", 1250), "spada......1.250,00 €");
```

# Suggerimenti
1. `str_pad($cosa, 11, ".")` aggiunge i puntini.
2. `number_format($prezzo, 2, ",", ".")`

# Soluzione
```php
<?php
function scontrino(string $cosa, float $prezzo): string {
    return str_pad($cosa, 11, ".") . number_format($prezzo, 2, ",", ".") . " €";
}
```
