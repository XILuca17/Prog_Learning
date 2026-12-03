---
title: "Vero o falso"
type: code
xp: 25
---

# Spiegazione
Un **confronto** produce `true` o `false`:

| | |
|---|---|
| `===` uguale | `!==` diverso |
| `<` `>` | minore, maggiore |
| `<=` `>=` | minore o uguale, maggiore o uguale |

Usa sempre `===` (tre uguali): confronta anche il tipo, quindi `5 === "5"` è `false`.

# Esempio
```javascript
console.log(5 > 3, 2 === 3, 5 === "5");
```

# Esercizio
Con `const vite = 0`, crea la costante `sconfitto` che vale `true` se le vite sono uguali a 0 (usa un confronto).

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("sconfitto", sconfitto, true);
```

# Suggerimenti
1. Il confronto di uguaglianza è `===`.
2. `const sconfitto = vite === 0;`

# Soluzione
```javascript
const vite = 0;
const sconfitto = vite === 0;
```
