---
title: "Array associativi"
type: code
xp: 25
---

# Spiegazione
Un array può avere **chiavi** con un nome invece dei numeri (come un dizionario):

```php
$eroe = ["nome" => "Ada", "livello" => 7];
echo $eroe["nome"];
$eroe["oro"] = 50;      // aggiunge
$eroe["livello"]++;     // modifica
```

# Esempio
```php
<?php
$capitali = ["Italia" => "Roma", "Francia" => "Parigi"];
echo $capitali["Francia"] . "\n";
```

# Esercizio
Crea `$drago` con `"nome" => "Fiamma"` e `"vita" => 100`; poi aggiungi `"elemento" => "fuoco"` e togli 30 alla vita.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
eq("drago", $drago, ["nome" => "Fiamma", "vita" => 70, "elemento" => "fuoco"]);
```

# Suggerimenti
1. La freccia `=>` collega chiave e valore.
2. `$drago["vita"] -= 30;`

# Soluzione
```php
<?php
$drago = ["nome" => "Fiamma", "vita" => 100];
$drago["elemento"] = "fuoco";
$drago["vita"] -= 30;
```
