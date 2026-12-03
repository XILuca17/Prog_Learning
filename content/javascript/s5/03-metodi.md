---
title: "Maiuscole e spazi"
type: code
xp: 25
---

# Spiegazione
Alcuni metodi delle stringhe (restituiscono una **nuova** stringa):

```javascript
"  Ciao  ".trim();      // "Ciao"
"ciao".toUpperCase();   // "CIAO"
"CIAO".toLowerCase();   // "ciao"
```

# Esempio
```javascript
console.log("  drago rosso ".trim().toUpperCase());
```

# Esercizio
Definisci `capitalizza(parola)`: toglie gli spazi ai lati e mette la prima lettera maiuscola e le altre minuscole (`"  pIXEL "` → `"Pixel"`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("pIXEL", capitalizza("  pIXEL "), "Pixel");
eq("ada", capitalizza("ada"), "Ada");
```

# Suggerimenti
1. Prima `trim()`.
2. Poi `p[0].toUpperCase() + p.slice(1).toLowerCase()`.

# Soluzione
```javascript
function capitalizza(parola) {
  const p = parola.trim();
  return p[0].toUpperCase() + p.slice(1).toLowerCase();
}
```
