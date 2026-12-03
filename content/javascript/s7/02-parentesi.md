---
title: "Proprietà con un nome variabile"
type: code
xp: 25
---

# Spiegazione
Se il nome della proprietà è in una variabile si usano le **quadre**. `in` dice se la proprietà esiste:

```javascript
const prezzi = { spada: 50 };
const cosa = "spada";
prezzi[cosa];          // 50
"arco" in prezzi;      // false
prezzi.arco ?? 0;      // 0  (?? = "se manca, usa...")
```

# Esempio
```javascript
const listino = { mela: 1 };
const k = "mela";
console.log(listino[k], "pera" in listino);
```

# Esercizio
Definisci `prezzo(listino, oggetto)`: il prezzo dall'oggetto `listino`, oppure `-1` se manca.

# Codice
```javascript
// scrivi qui
```

# Test
```javascript
eq("presente", prezzo({ spada: 50 }, "spada"), 50);
eq("assente", prezzo({ spada: 50 }, "arco"), -1);
```

# Suggerimenti
1. `listino[oggetto]` legge la proprietà.
2. `oggetto in listino ? ... : -1`

# Soluzione
```javascript
function prezzo(listino, oggetto) {
  return oggetto in listino ? listino[oggetto] : -1;
}
```
