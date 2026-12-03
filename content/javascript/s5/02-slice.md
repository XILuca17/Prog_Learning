---
title: "Pezzi di stringa: slice"
type: code
xp: 25
---

# Spiegazione
`slice(inizio, fine)` prende un pezzo (la fine è esclusa); con un numero negativo conta dalla fine:

```javascript
const s = "programmare";
s.slice(0, 3);   // "pro"
s.slice(3);      // "grammare"
s.slice(-2);     // "re"
```

# Esempio
```javascript
console.log("dragone".slice(0, 5));
```

# Esercizio
Definisci `codice(nome)`: le prime 3 lettere seguite dalle ultime 2 (`"Leonardo"` → `"Leodo"`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("Leonardo", codice("Leonardo"), "Leodo");
eq("Pixel", codice("Pixel"), "Pixel");
```

# Suggerimenti
1. Le prime 3: `nome.slice(0, 3)`.
2. Le ultime 2: `nome.slice(-2)`.

# Soluzione
```javascript
function codice(nome) {
  return nome.slice(0, 3) + nome.slice(-2);
}
```
