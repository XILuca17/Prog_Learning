---
title: "Cercare nel testo"
type: code
xp: 25
---

# Spiegazione
- `testo.includes("ago")` → `true` se lo contiene
- `testo.indexOf("ago")` → la posizione, o `-1`
- `testo.startsWith("Ciao")`, `testo.endsWith("!")`

# Esempio
```javascript
const frase = "banana";
console.log(frase.includes("nan"), frase.indexOf("n"), frase.endsWith("a"));
```

# Esercizio
Definisci `eDomanda(frase)`: `true` se la frase (senza spazi ai lati) finisce con `?` e inizia con una delle parole `"Come"`, `"Dove"` o `"Chi"`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("domanda", eDomanda("Dove sei? "), true);
eq("senza ?", eDomanda("Come va"), false);
eq("altra parola", eDomanda("Perché?"), false);
```

# Suggerimenti
1. `f.endsWith("?")`
2. Unisci le tre `startsWith` con `||`, e il tutto con `&&`.

# Soluzione
```javascript
function eDomanda(frase) {
  const f = frase.trim();
  return f.endsWith("?") && (f.startsWith("Come") || f.startsWith("Dove") || f.startsWith("Chi"));
}
```
