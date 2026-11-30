---
title: Array e cicli
type: fill
xp: 25
---

# Spiegazione
Un **array** è una lista ordinata: `const zaino = ["spada", "scudo"];`

- `zaino.length` → quanti elementi
- `zaino.push("mappa")` → aggiunge in fondo
- `zaino[0]` → il primo elemento

Puoi scorrerlo con `for (const x of zaino) { ... }` oppure usare i metodi:

- `.map(f)` crea un nuovo array trasformando ogni elemento
- `.filter(f)` tiene solo gli elementi per cui `f` dà `true`
- `.reduce(f, iniziale)` combina tutto in un solo valore

Le **arrow function** sono funzioni brevi: `x => x * 2`.

# Esempio
```javascript
const numeri = [1, 2, 3, 4];
console.log(numeri.map(n => n * 10));          // [ 10, 20, 30, 40 ]
console.log(numeri.filter(n => n % 2 === 0));  // [ 2, 4 ]
console.log(numeri.reduce((s, n) => s + n, 0)); // 10
```

# Esercizio
Completa la funzione `statistiche(voti)` che restituisce un oggetto con:
- `promossi`: quanti voti sono **almeno 6**
- `media`: la media dei voti

# Codice
```javascript
function statistiche(voti) {
  const promossi = voti.___(v => v >= 6).length;
  const somma = voti.___((s, v) => s + v, ___);
  return { promossi: promossi, media: somma / voti.___ };
}

console.log(statistiche([4, 6, 8]));
```

# Test
```javascript
eq("[4, 6, 8]", statistiche([4, 6, 8]), { promossi: 2, media: 6 });
eq("tutti promossi", statistiche([10, 7]), { promossi: 2, media: 8.5 });
eq("nessun promosso", statistiche([3, 5]), { promossi: 0, media: 4 });
```

# Suggerimenti
1. Per tenere solo alcuni elementi si usa `filter`; per sommarli `reduce`.
2. Il valore iniziale della somma è `0`.
3. Il numero di elementi di un array è la proprietà `length`.

# Soluzione
```javascript
function statistiche(voti) {
  const promossi = voti.filter(v => v >= 6).length;
  const somma = voti.reduce((s, v) => s + v, 0);
  return { promossi: promossi, media: somma / voti.length };
}

console.log(statistiche([4, 6, 8]));
```
