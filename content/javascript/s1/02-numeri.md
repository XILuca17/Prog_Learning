---
title: "Testo e numeri"
type: code
xp: 25
---

# Spiegazione
I **numeri** si scrivono senza virgolette e si possono calcolare; il testo tra virgolette resta testo:

```javascript
console.log(7 + 3);     // 10
console.log("7 + 3");   // 7 + 3
```

`console.log` accetta più valori separati da virgole e li stampa con uno spazio in mezzo.

# Esempio
```javascript
console.log("Punti:", 40 + 2);
```

# Esercizio
Stampa su una riga il testo `Risultato:` seguito dal **calcolo** di `12 * 8` (deve uscire `Risultato: 96`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
check("stampa Risultato: 96", OUTPUT.trim() === "Risultato: 96", "atteso: Risultato: 96");
```

# Suggerimenti
1. Due valori per `console.log`: il testo e il calcolo.
2. `console.log("Risultato:", 12 * 8);`

# Soluzione
```javascript
console.log("Risultato:", 12 * 8);
```
