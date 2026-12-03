---
title: "Variabili nel testo"
type: code
xp: 25
---

# Spiegazione
Dentro le virgolette **doppie** PHP sostituisce le variabili con il loro valore (*interpolazione*). Con le graffe è più sicuro:

```php
$nome = "Ada";
echo "Ciao $nome!\n";
echo "Livello {$livello}\n";
```

Con le virgolette **singole** invece non succede: `'Ciao $nome'` resta così com'è.

# Esempio
```php
<?php
$oro = 30;
echo "Hai {$oro} monete\n";
```

# Esercizio
Con `$eroe = "Luna"` e `$livello = 4`, stampa `Luna è al livello 4` usando l'interpolazione.

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
check("frase giusta", trim($OUTPUT) === "Luna è al livello 4", "atteso: Luna è al livello 4");
```

# Suggerimenti
1. Usa le virgolette doppie.
2. `echo "{$eroe} è al livello {$livello}\n";`

# Soluzione
```php
<?php
$eroe = "Luna";
$livello = 4;
echo "{$eroe} è al livello {$livello}\n";
```
