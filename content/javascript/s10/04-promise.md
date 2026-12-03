---
title: "Promise: risultati che arriveranno"
type: code
xp: 25
---

# Spiegazione
Una **Promise** rappresenta un risultato **futuro** (un caricamento, un timer…). Si crea con `resolve` e si legge con `.then`:

```javascript
const attesa = new Promise((resolve) => {
  setTimeout(() => resolve("pronto!"), 10);
});
attesa.then((v) => console.log(v));
```

# Esempio
```javascript
Promise.resolve(42).then((v) => console.log("valore:", v));
```

# Esercizio
Definisci `aspetta(ms, valore)`: restituisce una Promise che dopo `ms` millisecondi si risolve con `valore` (usa `setTimeout`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
check("restituisce una Promise", aspetta(1, 0) instanceof Promise);
eq("valore", await aspetta(5, "ok"), "ok");
```

# Suggerimenti
1. `return new Promise((resolve) => { ... });`
2. Dentro: `setTimeout(() => resolve(valore), ms);`

# Soluzione
```javascript
function aspetta(ms, valore) {
  return new Promise((resolve) => {
    setTimeout(() => resolve(valore), ms);
  });
}
```
