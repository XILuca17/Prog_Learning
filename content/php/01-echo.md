---
title: echo e variabili
type: code
xp: 20
---

# Spiegazione
Un file PHP inizia con `<?php`. Per stampare si usa `echo`, e ogni istruzione finisce con il **punto e virgola** `;`.

Le variabili iniziano sempre con il dollaro `$`:

```php
<?php
$nome = "Ada";
echo "Ciao $nome\n";
```

- tra virgolette **doppie** le variabili vengono sostituite dal loro valore
- tra apici **singoli** no: `'Ciao $nome'` stampa proprio `$nome`
- `\n` va a capo
- il punto `.` unisce le stringhe: `"a" . "b"` → `"ab"`

# Esempio
```php
<?php
$monete = 7;
echo "Hai $monete monete\n";
echo 'Totale: ' . ($monete * 2) . "\n";
```

# Esercizio
Crea le variabili `$eroe` con valore `"Luna"` e `$livello` con valore `5`, poi stampa:

```output
Luna è al livello 5
Prossimo livello: 6
```

# Codice
```php
<?php
// scrivi qui

```

# Output atteso
```
Luna è al livello 5
Prossimo livello: 6
```

# Suggerimenti
1. `$eroe = "Luna";` e `$livello = 5;` (non dimenticare i `;`).
2. Con le virgolette doppie puoi scrivere `echo "$eroe è al livello $livello\n";`
3. Per la seconda riga usa il punto: `echo "Prossimo livello: " . ($livello + 1) . "\n";`

# Soluzione
```php
<?php
$eroe = "Luna";
$livello = 5;
echo "$eroe è al livello $livello\n";
echo "Prossimo livello: " . ($livello + 1) . "\n";
```
