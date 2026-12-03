---
title: "Boss: la torre dei cento piani"
type: boss
xp: 120
---

# Spiegazione
Ogni fase richiede un ciclo diverso.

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
Scrivi `pariFino(n)`: l'array dei numeri pari da 2 a n compreso.

# Test 1
```javascript
eq("fino a 10", pariFino(10), [2, 4, 6, 8, 10]);
eq("fino a 1", pariFino(1), []);
```

# Suggerimenti 1
1. Un `for` che parte da 2 e sale di 2.
2. Aggiungi con `push`.

# Fase 2
Scrivi `scale(piani)`: quante scale servono se ognuna fa salire 3 piani (l'ultima può salirne meno). Usa un `while`.

# Test 2
```javascript
eq("10 piani", scale(10), 4);
eq("9 piani", scale(9), 3);
eq("0 piani", scale(0), 0);
```

# Suggerimenti 2
1. Parti da `saliti = 0` e `n = 0`.
2. `while (saliti < piani) { saliti += 3; n++; }`

# Fase 3
Scrivi `quadrato(n)`: una stringa di n righe con n `#`, separate da `\n` (senza a capo finale).

# Test 3
```javascript
eq("2", quadrato(2), "##\n##");
eq("3", quadrato(3).split("#").length - 1, 9);
```

# Suggerimenti 3
1. Raccogli le righe in un array: `"#".repeat(n)`.
2. `righe.join("\n")` le unisce.

# Suggerimenti
1. Un `for` che parte da 2 e sale di 2.
2. Aggiungi con `push`.

# Soluzione
```javascript
function pariFino(n) {
  const r = [];
  for (let i = 2; i <= n; i += 2) r.push(i);
  return r;
}

function scale(piani) {
  let saliti = 0;
  let n = 0;
  while (saliti < piani) {
    saliti += 3;
    n++;
  }
  return n;
}

function quadrato(n) {
  const righe = [];
  for (let i = 0; i < n; i++) righe.push("#".repeat(n));
  return righe.join("\n");
}
```
