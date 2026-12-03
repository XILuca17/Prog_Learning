---
title: "Boss: l'alchimista delle formule"
type: boss
xp: 120
---

# Spiegazione
L'alchimista parla solo per funzioni.

# Esempio
```javascript
// scrivi qui
```

# Esercizio
Il boss ha **3 vite**: ogni fase superata gliene toglie una. Scrivi tutto nello stesso editor: le fasi si aggiungono una all'altra.

# Codice
```javascript
// scrivi qui
```

# Fase 1
Scrivi `celsiusAFahrenheit(c)` (F = C × 9 / 5 + 32) come arrow function.

# Test 1
```javascript
eq("0 gradi", celsiusAFahrenheit(0), 32);
eq("100 gradi", celsiusAFahrenheit(100), 212);
```

# Suggerimenti 1
1. `const celsiusAFahrenheit = (c) => c * 9 / 5 + 32;`
2. Una sola riga.

# Fase 2
Scrivi `descrivi(c, unita = "C")`: `"20 C"`, oppure con `"F"` la temperatura convertita: `"68 F"`.

# Test 2
```javascript
eq("celsius", descrivi(20), "20 C");
eq("fahrenheit", descrivi(20, "F"), "68 F");
```

# Suggerimenti 2
1. Valore predefinito `unita = "C"`.
2. Se `unita === "F"` usa `celsiusAFahrenheit(c)`.

# Fase 3
Scrivi `converti(lista, f)`: applica la funzione `f` a ogni temperatura e restituisce il nuovo array.

# Test 3
```javascript
eq("converte", converti([0, 100], celsiusAFahrenheit), [32, 212]);
```

# Suggerimenti 3
1. Un ciclo con `push(f(t))`.
2. Oppure `lista.map(f)`.

# Suggerimenti
1. `const celsiusAFahrenheit = (c) => c * 9 / 5 + 32;`
2. Una sola riga.

# Soluzione
```javascript
const celsiusAFahrenheit = (c) => c * 9 / 5 + 32;

function descrivi(c, unita = "C") {
  if (unita === "F") return `${celsiusAFahrenheit(c)} F`;
  return `${c} C`;
}

function converti(lista, f) {
  const r = [];
  for (const t of lista) r.push(f(t));
  return r;
}
```
