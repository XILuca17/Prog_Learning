---
title: "Destrutturazione"
type: code
xp: 25
---

# Spiegazione
La **destrutturazione** estrae proprietà o elementi in variabili:

```javascript
const { nome, livello } = eroe;       // da un oggetto
const [primo, secondo] = classifica;  // da un array
function saluta({ nome }) { ... }     // anche nei parametri
```

# Esempio
```javascript
const punto = { x: 3, y: 4 };
const { x, y } = punto;
console.log(x + y);
```

# Esercizio
Definisci `distanza(p, q)` destrutturando i parametri `{ x, y }`: la distanza "a scacchiera" `|x1 - x2| + |y1 - y2|` (`Math.abs`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("distanza", distanza({ x: 1, y: 2 }, { x: 4, y: 6 }), 7);
eq("stesso punto", distanza({ x: 0, y: 0 }, { x: 0, y: 0 }), 0);
```

# Suggerimenti
1. Puoi rinominare: `{ x: x1, y: y1 }`.
2. Oppure dentro la funzione: `const { x, y } = p;`.

# Soluzione
```javascript
function distanza({ x: x1, y: y1 }, { x: x2, y: y2 }) {
  return Math.abs(x1 - x2) + Math.abs(y1 - y2);
}
```
