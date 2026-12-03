---
title: "Leggere le condizioni"
type: predict
xp: 20
---

# Spiegazione
Segui le condizioni dall'alto: con `if / else if / else` viene eseguito **un solo** ramo.

# Esempio
```javascript
const x = 3;
if (x > 2) {
  console.log("grande");
}
```

# Esercizio
Prevedi esattamente cosa stampa il programma, riga per riga.

# Codice
```javascript
const livello = 8;
const oro = 40;
if (livello > 10) {
  console.log("veterano");
} else if (livello > 5 && oro > 50) {
  console.log("ricco");
} else if (livello > 5) {
  console.log("esperto");
} else {
  console.log("novizio");
}
console.log(oro > 100 ? "spendi" : "risparmia");
```

# Suggerimenti
1. Il primo `if` è falso; nel secondo ramo serve anche `oro > 50`.
2. L'ultima riga è indipendente.

# Soluzione
```
esperto
risparmia
```
