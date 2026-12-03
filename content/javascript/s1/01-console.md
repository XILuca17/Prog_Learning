---
title: "Stampare con console.log"
type: code
xp: 25
---

# Spiegazione
`console.log(...)` mostra un messaggio. Il **testo** (stringa) va tra virgolette e ogni istruzione finisce con il punto e virgola:

```javascript
console.log("Ciao!");
```

Ogni `console.log` va a capo da solo.

# Esempio
```javascript
console.log("Benvenuto in PixelCode");
```

# Esercizio
Stampa esattamente la riga `Ciao, mondo!`

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
check("stampa Ciao, mondo!", OUTPUT.trim() === "Ciao, mondo!", "atteso: Ciao, mondo!");
```

# Suggerimenti
1. Il testo va tra virgolette dentro le parentesi.
2. `console.log("Ciao, mondo!");`

# Soluzione
```javascript
console.log("Ciao, mondo!");
```
