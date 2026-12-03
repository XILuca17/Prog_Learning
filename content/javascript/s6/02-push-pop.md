---
title: "Aggiungere e togliere"
type: code
xp: 25
---

# Spiegazione
- `arr.push(x)` aggiunge in fondo
- `arr.pop()` toglie (e restituisce) l'ultimo
- `arr.unshift(x)` aggiunge all'inizio
- `arr.shift()` toglie il primo

# Esempio
```javascript
const pila = [1, 2];
pila.push(3);
console.log(pila.pop(), pila.length);
```

# Esercizio
Definisci `turno(coda, nuovo)`: aggiunge `nuovo` in fondo alla coda, toglie il **primo** elemento e lo restituisce.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const c = ["Ada", "Bob"];
eq("esce il primo", turno(c, "Cid"), "Ada");
eq("coda aggiornata", c, ["Bob", "Cid"]);
```

# Suggerimenti
1. Prima `coda.push(nuovo)`.
2. Poi `return coda.shift();`.

# Soluzione
```javascript
function turno(coda, nuovo) {
  coda.push(nuovo);
  return coda.shift();
}
```
