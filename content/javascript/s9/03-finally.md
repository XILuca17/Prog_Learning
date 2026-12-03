---
title: "Sempre e comunque: finally"
type: code
xp: 25
---

# Spiegazione
`finally` si esegue **sempre**, che ci sia stato un errore o no: serve per "rimettere a posto".

```javascript
try {
  rischioso();
} catch (e) {
  console.log("errore");
} finally {
  console.log("fine");
}
```

# Esempio
```javascript
try {
  console.log("provo");
} finally {
  console.log("fine");
}
```

# Esercizio
Definisci `prova(f, registro)`: esegue `f()`; aggiunge a `registro` (array) `"ok"` se va bene o `"errore"` se lancia, e **in ogni caso** `"fine"`. Restituisce il risultato di `f()` o `null`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const r = [];
eq("valido", prova(() => 5, r), 5);
eq("registro ok", r, ["ok", "fine"]);
const r2 = [];
eq("errore", prova(() => { throw new Error("x"); }, r2), null);
eq("registro errore", r2, ["errore", "fine"]);
```

# Suggerimenti
1. `"ok"` dopo `f()` nel `try`, `"errore"` nel `catch`.
2. `"fine"` nel `finally`.

# Soluzione
```javascript
function prova(f, registro) {
  let risultato = null;
  try {
    risultato = f();
    registro.push("ok");
  } catch (e) {
    registro.push("errore");
  } finally {
    registro.push("fine");
  }
  return risultato;
}
```
