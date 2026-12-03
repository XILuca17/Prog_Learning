---
title: "Contare con un oggetto"
type: code
xp: 25
---

# Spiegazione
Un uso classico: contare quante volte compare ogni elemento.

```javascript
const conteggi = {};
for (const p of parole) {
  conteggi[p] = (conteggi[p] ?? 0) + 1;
}
```

# Esempio
```javascript
const c = {};
for (const l of "mamma") c[l] = (c[l] ?? 0) + 1;
console.log(c.m, c.a);
```

# Esercizio
Definisci `contaParole(frase)`: un oggetto con quante volte compare ogni parola (in minuscolo).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("conteggi", contaParole("Il gatto e il topo"), { il: 2, gatto: 1, e: 1, topo: 1 });
```

# Suggerimenti
1. Parti da `const c = {};`.
2. `c[p] = (c[p] ?? 0) + 1;`

# Soluzione
```javascript
function contaParole(frase) {
  const c = {};
  for (const p of frase.toLowerCase().split(" ")) {
    c[p] = (c[p] ?? 0) + 1;
  }
  return c;
}
```
