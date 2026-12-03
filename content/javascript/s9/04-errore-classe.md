---
title: "Errori personalizzati"
type: code
xp: 25
---

# Spiegazione
Puoi creare i tuoi tipi di errore estendendo `Error`, e riconoscerli con `instanceof`:

```javascript
class PozioneFinita extends Error {}

try {
  throw new PozioneFinita("borsa vuota");
} catch (e) {
  if (e instanceof PozioneFinita) console.log("compra pozioni!");
}
```

# Esempio
```javascript
class TroppoCaldo extends Error {}
try {
  throw new TroppoCaldo("40 gradi");
} catch (e) {
  console.log(e instanceof TroppoCaldo, e.message);
}
```

# Esercizio
Crea l'errore `ManaInsufficiente` e la funzione `lancia(mana, costo)`: restituisce il mana rimasto, oppure lancia `ManaInsufficiente` se il costo supera il mana.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("lancio", lancia(20, 5), 15);
let preso = false;
try {
  lancia(3, 10);
} catch (e) {
  preso = e instanceof ManaInsufficiente;
}
check("lancia ManaInsufficiente", preso, "deve lanciare ManaInsufficiente");
check("è un Error", new ManaInsufficiente("x") instanceof Error);
```

# Suggerimenti
1. `class ManaInsufficiente extends Error {}`
2. Nella funzione `throw new ManaInsufficiente(...)`.

# Soluzione
```javascript
class ManaInsufficiente extends Error {}

function lancia(mana, costo) {
  if (costo > mana) throw new ManaInsufficiente("mana insufficiente");
  return mana - costo;
}
```
