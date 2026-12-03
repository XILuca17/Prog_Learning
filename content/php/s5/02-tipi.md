---
title: "Tipi dei parametri e del ritorno"
type: code
xp: 25
---

# Spiegazione
In PHP moderno si scrivono i **tipi**: davanti ai parametri e dopo i due punti per il ritorno. Se arriva un tipo sbagliato, PHP dà errore.

```php
function saluta(string $nome, int $volte): string {
    return str_repeat("Ciao $nome! ", $volte);
}
```

Tipi comuni: `int`, `float`, `string`, `bool`, `array`.

# Esempio
```php
<?php
function quadrato(int $x): int {
    return $x * $x;
}
echo quadrato(7) . "\n";
```

# Esercizio
Definisci `etichetta(string $nome, int $quantita): string` che restituisce ad esempio `"3 x mela"`.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("etichetta", etichetta("mela", 3), "3 x mela");
$f = new ReflectionFunction("etichetta");
check("tipi dei parametri", (string) $f->getParameters()[0]->getType() === "string" && (string) $f->getParameters()[1]->getType() === "int", "parametri tipizzati: string e int");
check("tipo di ritorno", (string) $f->getReturnType() === "string", "ritorno di tipo string");
```

# Suggerimenti
1. `function etichetta(string $nome, int $quantita): string`
2. Interpolazione: `"{$quantita} x {$nome}"`.

# Soluzione
```php
<?php
function etichetta(string $nome, int $quantita): string {
    return "{$quantita} x {$nome}";
}
```
