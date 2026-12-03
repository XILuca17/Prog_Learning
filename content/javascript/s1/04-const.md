---
title: "Costanti con const"
type: code
xp: 25
---

# Spiegazione
`const` crea una variabile che **non può essere riassegnata**. Usala per i valori che non cambiano: è la scelta predefinita in JavaScript moderno.

```javascript
const nome = "Ada";
const anni = 36;
// nome = "Bob";  ← errore!
```

# Esempio
```javascript
const PI = 3.14;
const raggio = 2;
console.log(PI * raggio * raggio);
```

# Esercizio
Crea le costanti `eroe` con valore `"Luna"` e `livello` con valore `4`, e la costante `prossimo` uguale a `livello + 1`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("eroe", eroe, "Luna");
eq("livello", livello, 4);
eq("prossimo", prossimo, 5);
```

# Suggerimenti
1. Una `const` per riga.
2. `const prossimo = livello + 1;`

# Soluzione
```javascript
const eroe = "Luna";
const livello = 4;
const prossimo = livello + 1;
```
