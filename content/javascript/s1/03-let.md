---
title: "Variabili con let"
type: code
xp: 25
---

# Spiegazione
Una **variabile** conserva un valore con un nome. Si crea con `let` e può cambiare:

```javascript
let vite = 3;
vite = vite - 1;   // ora 2
vite += 5;         // ora 7
```

# Esempio
```javascript
let oro = 50;
oro += 10;
console.log(oro);
```

# Esercizio
Crea `let monete = 20`, poi **aggiungi 15** e infine **raddoppia** il valore, aggiornando sempre la stessa variabile.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("monete finali", monete, 70);
```

# Suggerimenti
1. `monete += 15` e poi `monete *= 2`.
2. Alla fine deve valere 70.

# Soluzione
```javascript
let monete = 20;
monete += 15;
monete *= 2;
```
