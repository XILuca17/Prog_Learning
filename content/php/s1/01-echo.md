---
title: "Stampare con echo"
type: code
xp: 25
---

# Spiegazione
Un file PHP inizia con `<?php`. Per stampare si usa `echo`; il testo va tra virgolette e ogni istruzione finisce con `;`.

```php
<?php
echo "Ciao!\n";
```

`\n` dentro le virgolette doppie significa **a capo**.

# Esempio
```php
<?php
echo "Benvenuto in PixelCode\n";
```

# Esercizio
Stampa esattamente la riga `Ciao, mondo!`

# Codice
```php
<?php
// scrivi qui
```

# Test
```php
check("stampa Ciao, mondo!", trim($OUTPUT) === "Ciao, mondo!", "atteso: Ciao, mondo!");
```

# Suggerimenti
1. `echo "Ciao, mondo!\n";`
2. Attenzione a maiuscole e punteggiatura.

# Soluzione
```php
<?php
echo "Ciao, mondo!\n";
```
