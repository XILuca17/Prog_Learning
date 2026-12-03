---
title: "Closure: funzioni con memoria"
type: code
xp: 25
---

# Spiegazione
Una funzione creata dentro un'altra **ricorda** le variabili del posto in cui è nata, anche dopo: è una *closure*.

```javascript
function creaContatore() {
  let n = 0;
  return () => ++n;
}
const conta = creaContatore();
conta();   // 1
conta();   // 2
```

# Esempio
```javascript
function moltiplicatore(k) {
  return (x) => x * k;
}
const triplo = moltiplicatore(3);
console.log(triplo(5));
```

# Esercizio
Definisci `creaSalvadanaio()`: restituisce una funzione `versa(x)` che aggiunge `x` a un totale privato e restituisce il totale aggiornato. Ogni salvadanaio ha il suo totale.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
const a = creaSalvadanaio();
const b = creaSalvadanaio();
a(5);
eq("a", a(10), 15);
eq("b separato", b(1), 1);
```

# Suggerimenti
1. Una variabile `let totale = 0;` dentro `creaSalvadanaio`.
2. Restituisci una funzione che la aggiorna.

# Soluzione
```javascript
function creaSalvadanaio() {
  let totale = 0;
  return (x) => {
    totale += x;
    return totale;
  };
}
```
