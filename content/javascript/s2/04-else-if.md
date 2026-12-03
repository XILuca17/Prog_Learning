---
title: "Più casi: else if"
type: code
xp: 25
---

# Spiegazione
`else if` aggiunge altri casi, controllati **in ordine**: vince il primo vero.

```javascript
if (voto >= 9) {
  giudizio = "ottimo";
} else if (voto >= 6) {
  giudizio = "sufficiente";
} else {
  giudizio = "insufficiente";
}
```

# Esempio
```javascript
const temp = 18;
if (temp > 25) {
  console.log("caldo");
} else if (temp > 15) {
  console.log("mite");
} else {
  console.log("freddo");
}
```

# Esercizio
Completa `rango(punti)`: `"oro"` se almeno 90, `"argento"` se almeno 70, `"bronzo"` se almeno 50, altrimenti `"nessuno"`.

# Codice
```javascript
function rango(punti) {
  // scrivi qui
}
```

# Test
```javascript
eq("95", rango(95), "oro");
eq("70", rango(70), "argento");
eq("55", rango(55), "bronzo");
eq("10", rango(10), "nessuno");
```

# Suggerimenti
1. Parti dalla soglia più alta.
2. Un `if`, due `else if` e un `else`.

# Soluzione
```javascript
function rango(punti) {
  if (punti >= 90) {
    return "oro";
  } else if (punti >= 70) {
    return "argento";
  } else if (punti >= 50) {
    return "bronzo";
  } else {
    return "nessuno";
  }
}
```
