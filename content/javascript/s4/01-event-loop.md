---
title: L'event loop
type: predict
xp: 30
---

# Spiegazione
JavaScript esegue **una cosa alla volta** (un solo thread). Le operazioni lente (timer, rete, file) non bloccano il programma: vengono messe in coda e i loro "callback" vengono eseguiti più tardi.

L'ordine è:

1. prima tutto il codice **sincrono** (quello scritto riga per riga)
2. poi le **microtask**: i `.then` delle Promise e `queueMicrotask`
3. poi le **macrotask**: i `setTimeout` (anche con ritardo 0!), in ordine di scadenza

# Esempio
```javascript
setTimeout(() => console.log("timer"), 0);
console.log("subito");
// stampa: subito, timer
```

# Esercizio
Prevedi esattamente in che ordine vengono stampate le lettere.

# Codice
```javascript
console.log("A");
setTimeout(() => console.log("B"), 10);
setTimeout(() => console.log("C"), 0);
Promise.resolve().then(() => console.log("D"));
queueMicrotask(() => console.log("E"));
console.log("F");
```

# Suggerimenti
1. Prima il codice sincrono: A e F.
2. Poi le microtask, nell'ordine in cui sono state create: D ed E.
3. Infine i timer, prima quello con il ritardo più breve.

# Soluzione
```
A
F
D
E
C
B
```
