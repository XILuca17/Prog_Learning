---
title: "Ripetere N volte: for"
type: code
xp: 25
---

# Spiegazione
Il ciclo `for` ha tre parti: **inizio**, **condizione** per continuare, **passo**:

```javascript
for (let i = 0; i < 3; i++) {
  console.log("giro", i);   // giro 0, giro 1, giro 2
}
```

`i++` significa `i = i + 1`.

# Esempio
```javascript
for (let i = 1; i <= 3; i++) {
  console.log("*".repeat(i));
}
```

# Esercizio
Stampa i numeri da 0 a 4, uno per riga, con un ciclo `for`.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("da 0 a 4", OUTPUT.trim().split("\n"), ["0", "1", "2", "3", "4"]);
```

# Suggerimenti
1. Parti da `let i = 0` e continua finché `i < 5`.
2. Nel blocco `console.log(i);`.

# Soluzione
```javascript
for (let i = 0; i < 5; i++) {
  console.log(i);
}
```
