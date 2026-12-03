---
title: "Copiare e unire: spread"
type: code
xp: 25
---

# Spiegazione
I **tre puntini** `...` "spargono" un oggetto o un array dentro un altro: ottimo per fare **copie modificate** senza toccare l'originale.

```javascript
const base = { vita: 100, forza: 5 };
const boss = { ...base, vita: 500 };   // copia + modifica
const tutti = [...a, ...b];            // unisce due array
```

# Esempio
```javascript
const a = [1, 2];
const b = [...a, 3];
console.log(a.length, b.length);
```

# Esercizio
Definisci `potenzia(eroe)`: restituisce un **nuovo** oggetto uguale a `eroe` ma con `livello` aumentato di 1 (l'originale non va modificato).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const e = { nome: "Ada", livello: 3 };
eq("nuovo", potenzia(e), { nome: "Ada", livello: 4 });
eq("originale intatto", e.livello, 3);
```

# Suggerimenti
1. `{ ...eroe, livello: ... }`
2. Le proprietà scritte dopo lo spread sovrascrivono quelle copiate.

# Soluzione
```javascript
function potenzia(eroe) {
  return { ...eroe, livello: eroe.livello + 1 };
}
```
