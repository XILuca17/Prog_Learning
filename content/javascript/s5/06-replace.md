---
title: "Sostituire: replaceAll"
type: code
xp: 25
---

# Spiegazione
- `testo.replace(a, b)` sostituisce la **prima** occorrenza
- `testo.replaceAll(a, b)` le sostituisce **tutte**

```javascript
"ciao ciao".replaceAll("ciao", "hey");   // "hey hey"
```

# Esempio
```javascript
console.log("1.000.000".replaceAll(".", ""));
```

# Esercizio
Definisci `censura(frase, parola)`: sostituisce ogni occorrenza della parola con tanti `*` quante sono le sue lettere.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("bug", censura("un bug e un altro bug", "bug"), "un *** e un altro ***");
eq("niente", censura("tutto ok", "bug"), "tutto ok");
```

# Suggerimenti
1. `"*".repeat(parola.length)` crea gli asterischi.
2. `frase.replaceAll(parola, ...)`

# Soluzione
```javascript
function censura(frase, parola) {
  return frase.replaceAll(parola, "*".repeat(parola.length));
}
```
