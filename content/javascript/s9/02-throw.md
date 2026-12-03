---
title: "Segnalare un errore: throw"
type: code
xp: 25
---

# Spiegazione
Anche tu puoi **lanciare** un errore quando i dati non vanno bene:

```javascript
function impostaEta(eta) {
  if (eta < 0) throw new Error("età negativa");
  return eta;
}
```

# Esempio
```javascript
function radice(x) {
  if (x < 0) throw new Error("negativo");
  return Math.sqrt(x);
}
try {
  radice(-1);
} catch (e) {
  console.log(e.message);
}
```

# Esercizio
Definisci `preleva(saldo, importo)`: il nuovo saldo; se l'importo supera il saldo lancia un `Error` con messaggio `"saldo insufficiente"`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("prelievo", preleva(100, 30), 70);
let msg = null;
try {
  preleva(10, 50);
} catch (e) {
  msg = e.message;
}
eq("errore lanciato", msg, "saldo insufficiente");
```

# Suggerimenti
1. `throw new Error("saldo insufficiente");`
2. Altrimenti `return saldo - importo;`.

# Soluzione
```javascript
function preleva(saldo, importo) {
  if (importo > saldo) throw new Error("saldo insufficiente");
  return saldo - importo;
}
```
