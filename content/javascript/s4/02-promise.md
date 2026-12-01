---
title: Le Promise
type: code
xp: 30
---

# Spiegazione
Una **Promise** rappresenta un valore che arriverà in futuro. Può essere:

- *pending* (in attesa), poi **risolta** con un valore (`resolve`) o **rifiutata** con un errore (`reject`)

```javascript
const attendi = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

function dividi(a, b) {
  return new Promise((resolve, reject) => {
    if (b === 0) reject(new Error("divisione per zero"));
    else resolve(a / b);
  });
}

dividi(10, 2)
  .then((r) => r * 3)          // ogni then restituisce una nuova Promise
  .then((r) => console.log(r)) // 15
  .catch((e) => console.log("Errore:", e.message))
  .finally(() => console.log("fatto"));
```

# Esempio
```javascript
attendi(10).then(() => console.log("10 ms dopo"));
```

# Esercizio
Scrivi:

1. `ritarda(valore, ms)` → una Promise che si risolve con `valore` dopo `ms` millisecondi
2. `verificaEta(eta)` → una Promise che si risolve con `"ok"` se `eta >= 18`, altrimenti si rifiuta con un `Error` dal messaggio `"troppo giovane"`

# Codice
```javascript
function ritarda(valore, ms) {}

function verificaEta(eta) {}
```

# Test
```javascript
eq("ritarda", await ritarda("pronto", 5), "pronto");
eq("verifica ok", await verificaEta(20), "ok");
const errore = await verificaEta(12).then(() => "nessun errore", (e) => e.message);
eq("verifica rifiutata", errore, "troppo giovane");
check("è una Promise", ritarda(1, 1) instanceof Promise);
```

# Suggerimenti
1. `return new Promise((resolve) => setTimeout(() => resolve(valore), ms));`
2. In `verificaEta` usa `resolve("ok")` oppure `reject(new Error("troppo giovane"))`.

# Soluzione
```javascript
function ritarda(valore, ms) {
  return new Promise((resolve) => setTimeout(() => resolve(valore), ms));
}

function verificaEta(eta) {
  return new Promise((resolve, reject) => {
    if (eta >= 18) resolve("ok");
    else reject(new Error("troppo giovane"));
  });
}
```
