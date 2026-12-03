---
title: "Selezionare: filter"
type: code
xp: 25
---

# Spiegazione
`filter` tiene solo gli elementi per cui la funzione restituisce `true`:

```javascript
[1, 2, 3, 4].filter((n) => n % 2 === 0);   // [2, 4]
```

# Esempio
```javascript
const voti = [4, 7, 9];
console.log(voti.filter((v) => v >= 6).length);
```

# Esercizio
Definisci `sopraMedia(numeri)`: i numeri maggiori della media, nell'ordine originale. (Calcola prima la somma con un ciclo.)

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("sopra", sopraMedia([1, 5, 9, 3]), [5, 9]);
```

# Suggerimenti
1. Calcola la media prima di filtrare.
2. `numeri.filter((n) => n > media)`

# Soluzione
```javascript
function sopraMedia(numeri) {
  let somma = 0;
  for (const n of numeri) somma += n;
  const media = somma / numeri.length;
  return numeri.filter((n) => n > media);
}
```
