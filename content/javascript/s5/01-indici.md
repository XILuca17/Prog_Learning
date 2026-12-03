---
title: "Lettere e posizioni"
type: code
xp: 25
---

# Spiegazione
Ogni carattere di una stringa ha una **posizione** che parte da 0:

```javascript
const parola = "pixel";
parola[0];                  // "p"
parola.length;              // 5
parola[parola.length - 1];  // "l" (l'ultimo)
parola.at(-1);              // "l" anche così
```

# Esempio
```javascript
const nome = "Ada";
console.log(nome[1], nome.length);
```

# Esercizio
Definisci `inizialeEFinale(parola)`: una stringa con la prima e l'ultima lettera (`"drago"` → `"do"`).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("drago", inizialeEFinale("drago"), "do");
eq("re", inizialeEFinale("re"), "re");
```

# Suggerimenti
1. La prima è `parola[0]`.
2. L'ultima è `parola[parola.length - 1]` (o `parola.at(-1)`).

# Soluzione
```javascript
function inizialeEFinale(parola) {
  return parola[0] + parola[parola.length - 1];
}
```
